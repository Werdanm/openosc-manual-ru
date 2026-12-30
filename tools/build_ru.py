#!/usr/bin/env python3
"""Build or check the Russian edition of the ZT-703S manual.

  python3 tools/build_ru.py                    # web page and A4 PDF
  python3 tools/build_ru.py --formats html     # only the web page
  python3 tools/build_ru.py --release          # what a published edition has to pass
  python3 tools/build_ru.py --check            # only the text check (tools/check.py) on the Russian text

The original's tools are used as they are, so a merge of upstream meets no changes of ours in them. This file

 1. writes build/ru: the original's chapters, templates, board files, pictures' descriptions and stylesheet with the
    Russian ones laid over them. A file that has no translation yet is there in English;
 2. takes the pictures of the screens in Russian;
 3. points tools/build.py at that folder (its MANUAL) and gives it RussianBook, which changes what the templates print:
    menu paths and screen texts as "Русский (English)", chapter numbers, references to parts that are left out.

The Russian side: manual.ru.yml (titles), chapters_ru, templates_ru, boards_ru, shots.ru.yml, locale_ru, fonts.ru.lock.json
and assets/manual.ru.css. A file here that matches nothing in the original stops the build: it was renamed or removed there.
"""
import argparse
import datetime
import functools
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import check  # noqa: E402
import fonts  # noqa: E402
import openosc  # noqa: E402
import scpi  # noqa: E402
import shots  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
OVERLAY = REPO / "build/ru"
BOARD = "zt703s"
NO_BREAK = "\u00a0"
MONTHS = ("январь февраль март апрель май июнь июль август сентябрь октябрь ноябрь декабрь".split(),
          "января февраля марта апреля мая июня июля августа сентября октября ноября декабря".split())
PLEX = "IBM/plex"
PLEX_COMMIT = "73100777cf169aeaf7a71a2648dbc936d1defbaf"
PLEX_FILES = [f"packages/plex-sans/fonts/complete/ttf/IBMPlexSans-{style}.ttf"
              for style in ("Regular", "Italic", "SemiBold", "SemiBoldItalic", "Bold", "BoldItalic")]
PLEX_FILES += [f"packages/plex-mono/fonts/complete/ttf/IBMPlexMono-{style}.ttf" for style in ("Regular", "SemiBold")]
PLEX_FILES += ["packages/plex-sans/LICENSE.txt"]


def read_yaml(path):
    if not path.is_file():
        build.fail(f"{path.relative_to(REPO)} does not exist")
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def write_yaml(path, data):
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")


def note(message):
    print(f"manual: ru: {message}")


# ---- the files ----------------------------------------------------------------------------------

def lay_over(original, russian):
    """A folder of the original with the Russian files of the same names in the place of the English ones."""
    target = OVERLAY / original
    shutil.copytree(REPO / original, target)
    strays = [path.relative_to(REPO).as_posix() for path in (REPO / russian).rglob("*") if path.is_file()
              and not (REPO / original / path.relative_to(REPO / russian)).is_file()]
    if strays:
        build.fail(f"no file of {original}/ answers to: {', '.join(sorted(strays))}")
    shutil.copytree(REPO / russian, target, dirs_exist_ok=True)


def manifest():
    """manual.yml with the Russian titles, without the parts this edition leaves out."""
    book, russian = read_yaml(REPO / "manual.yml"), read_yaml(REPO / "manual.ru.yml")
    titles, parts, english = dict(russian["titles"]), dict(russian["parts"]), []
    book.update(title=russian["title"], tagline=russian["tagline"])
    skipped = set(russian["skip_parts"])
    unknown = skipped - {part["title"] for part in book["parts"]}
    if unknown:
        build.fail(f"manual.ru.yml: skip_parts names no part of manual.yml: {', '.join(sorted(unknown))}")
    panels = dict(russian["panels_elsewhere"])
    for entry in book["panels_elsewhere"]:
        if entry["class"] in panels:
            entry["what"] = panels.pop(entry["class"])
    if panels:
        build.fail(f"manual.ru.yml: panels_elsewhere names no class of manual.yml: {', '.join(panels)}")
    book["parts"] = [part for part in book["parts"] if part["title"] not in skipped]

    def for_board(node):
        return BOARD in node.get("boards", [BOARD])

    for part in book["parts"]:
        used = for_board(part)
        if used and part["title"] not in parts:
            english.append(part["title"])
        part["title"] = parts.pop(part["title"], part["title"])
        for chapter in part["chapters"]:
            for node, ident in [(chapter, chapter["id"])] + [
                    (section, f"{chapter['id']}/{section['id']}") for section in chapter.get("sections", [])]:
                if ident in titles:
                    node["title"] = titles.pop(ident)
                elif used and for_board(chapter) and for_board(node):
                    english.append(ident)
    if titles or parts:
        build.fail(f"manual.ru.yml has titles for what manual.yml does not have: {', '.join([*titles, *parts])}")
    if english:
        note(f"titles still in English: {', '.join(english)}")
    return book


def prepare():
    """Write build/ru."""
    shutil.rmtree(OVERLAY, ignore_errors=True)
    OVERLAY.mkdir(parents=True)
    lay_over("chapters", "chapters_ru")
    lay_over("templates", "templates_ru")
    shutil.copytree(REPO / "boards", OVERLAY / "boards")
    for path in sorted((REPO / "boards_ru").glob("*.yml")):
        write_yaml(OVERLAY / "boards" / path.name, {**read_yaml(REPO / "boards" / path.name), **read_yaml(path)})

    catalog, described = read_yaml(REPO / "shots.yml"), read_yaml(REPO / "shots.ru.yml")
    unknown = set(described) - set(catalog["shots"])
    if unknown:
        build.fail(f"shots.ru.yml describes pictures that shots.yml does not have: {', '.join(sorted(unknown))}")
    for name, words in described.items():
        catalog["shots"][name]["alt"] = words
    plain = [name for name, shot in catalog["shots"].items() if BOARD in shot.get("boards", [BOARD]) and name not in described]
    if plain:
        note(f"pictures described in English: {', '.join(plain)}")
    write_yaml(OVERLAY / "shots.yml", catalog)
    write_yaml(OVERLAY / "manual.yml", manifest())

    shutil.copytree(REPO / "assets", OVERLAY / "assets")
    (OVERLAY / "assets/manual.ru.css").unlink()
    with (OVERLAY / "assets/manual.css").open("a", encoding="utf-8") as sheet:
        sheet.write("\n" + (REPO / "assets/manual.ru.css").read_text(encoding="utf-8"))
    for name in read_yaml(REPO / "locale_ru/drawings.yml"):
        if name.startswith("assets/"):
            path = OVERLAY / name
            if not path.is_file():
                build.fail(f"locale_ru/drawings.yml: {name} is no longer in the original")
            path.write_text(russian_drawing(name, path.read_text(encoding="utf-8")), encoding="utf-8")
    (OVERLAY / "tools").mkdir()
    # The tool writes a page number that it has to correct with the word "page" itself.
    english, tool = 'content: " (page {number})"', (REPO / "tools/pdf.py").read_text(encoding="utf-8")
    if tool.count(english) != 1:
        build.fail(f"tools/pdf.py no longer writes {english!r}: read how it corrects a page number now")
    (OVERLAY / "tools/pdf.py").write_text(tool.replace(english, r'content: " (с.\\a0 {number})"'), encoding="utf-8")

    fonts.COMMITS[PLEX], fonts.FILES[PLEX], fonts.LOCK = PLEX_COMMIT, PLEX_FILES, OVERLAY / "fonts.lock.json"
    fonts.LOCK.write_text(json.dumps({**json.loads((REPO / "fonts.lock.json").read_text()),
                                      **json.loads((REPO / "fonts.ru.lock.json").read_text())}))


def pin_wiki():
    """Put our own clone of the wiki at the commit of openosc.lock. The tools cite wiki pages by line and read them from
    the working tree, which a fresh clone has at the wiki's newest state: every edit of the wiki would stop the build."""
    if not os.environ.get("OPENOSC_WIKI"):
        openosc.git(openosc.wiki(), "checkout", "--quiet", "--detach", openosc.lock()["wiki"])


# ---- the screens --------------------------------------------------------------------------------

def russian_screens(take, board, only=None):
    """The board's pictures with the firmware's screens in Russian: in place of tools/shots.py take(), called here first.

    The English pictures are taken too, and shots.json keeps their hashes: tools/release.py compares those with the ones
    openosc.accepted.json has from the original, so that a new release lists the screens it changed and not every one."""
    model, firmware = str(shots.load_board(board)["openosc_board"]), openosc.root()
    suffix = "" if model == "703" else f"-{model}"
    tested, emulator = firmware / f"build/tests/ui_screens{suffix}", firmware / f"build/emulator{suffix}"
    for old in tested.glob("ru-*.bmp"):  # so that a picture of an earlier run cannot stand in for a missing one
        old.unlink()
    pictures = take(board, only)
    catalog = shots.load_catalog(board)
    same = []
    for name, path in pictures.items():
        shot, english = catalog[name], shots.pixels(path)
        if shot.get("tool") == "screens":
            screen = tested / f"ru-{shot['screen']}.bmp"
            if not screen.is_file():
                build.fail(f"the firmware's screen test drew no Russian screen {shot['screen']!r}")
            path.write_bytes(shots.bmp_to_png(screen.read_bytes(), screen.name))
        else:
            # --language is ours: patches/0101-ru-emulator-language.patch.
            build.run([str(emulator / "emulator"), "--shots", str(emulator / "shots"), "--language", "ru",
                       "--script", str(shot.get("keys", "")), "--shot", str(path)], cwd=firmware,
                      stdout=subprocess.DEVNULL)
            shots.recompress(path)
        if shots.pixels(path) == english:
            same.append(name)
    if same:
        build.fail(f"these screens are the same in Russian as in English: {', '.join(same)}")
    # What the screen test found in Russian: a text cut short on the instrument is cut short in the picture.
    for line in (tested / "report.tsv").read_text(encoding="utf-8").splitlines() if (tested / "report.tsv").is_file() else []:
        if line.startswith("ru\t"):
            note(f"screen test: {' | '.join(line.split(chr(9))[1:])}")
    return pictures


# ---- the drawings -------------------------------------------------------------------------------

DRAWING_FACE = "IBM Plex Sans"  # The original's face for drawings has no Cyrillic.


def russian_drawing(name, page):
    """The drawing `name` of locale_ru/drawings.yml in Russian. `page` is the drawing (SVG), or the figure that holds it."""
    entry = read_yaml(REPO / "locale_ru/drawings.yml").get(name)
    if entry is None:
        build.fail(f"locale_ru/drawings.yml has no entry for the drawing {name}")
    words, used, english = entry["words"], set(), []

    def text(found):
        head, body = found.groups()
        spans = re.findall(r"<tspan\b([^>]*)>(.*?)</tspan>", body, re.S)
        plain = "\n".join(html.unescape(line) for _, line in spans) if spans else html.unescape(body)
        if plain not in words:
            # Signs, numbers and names of pins are the same in Russian: a word is what has two small letters in a row.
            if re.search(r"[a-z]{2}", plain):
                english.append(plain)
            return found.group(0)
        used.add(plain)
        lines = [html.escape(line, quote=False) for line in words[plain].split("\n")]
        if not spans:
            return f"<text{head}>{' '.join(lines)}</text>"
        places = [place for place, _ in spans]
        places += places[-1:] * (len(lines) - len(places))
        return f"<text{head}>" + "".join(f"<tspan{place}>{line}</tspan>" for place, line in zip(places, lines)) + "</text>"

    page = re.sub(r"<text\b([^>]*)>(.*?)</text>", text, page, flags=re.S)
    unused = [plain for plain in words if plain not in used]
    if english or unused:
        build.fail(f"locale_ru/drawings.yml, {name}: no Russian for {english}; no longer in the drawing: {unused}")
    if entry.get("alt"):
        page = re.sub(r'aria-label="[^"]*"', lambda _: f'aria-label="{html.escape(entry["alt"])}"', page, count=1)
        page = re.sub(r"<title>.*?</title>", lambda _: f"<title>{html.escape(entry['alt'], quote=False)}</title>", page,
                      count=1, flags=re.S)
    if entry.get("right"):
        def wider(found):
            left, top, width, height = map(float, found.group(1).split())
            return f'viewBox="{left:g} {top:g} {width + entry["right"]:g} {height:g}"'
        page = re.sub(r'viewBox="([^"]*)"', wider, page, count=1)
        page = re.sub(r'(<svg\b[^>]*? width=")([\d.]+)', lambda found: f"{found.group(1)}{float(found.group(2)) + entry['right']:g}",
                      page, count=1)
    return page.replace("Atkinson Hyperlegible Next", DRAWING_FACE).replace('xml:lang="en"', 'xml:lang="ru"')


# ---- the words ----------------------------------------------------------------------------------

class Labels:
    """Screen texts as "Русский (English)", from the firmware's catalogues and locale_ru/labels.yml."""

    def __init__(self):
        self.exact, self.folded, self.templates = {}, {}, []
        folder = openosc.root() / "locales"
        english, russian = (json.loads((folder / f"{code}.json").read_text(encoding="utf-8"))["strings"]
                            for code in ("en", "ru"))
        for key, text in english.items():
            other = russian.get(key)
            for form, words in self.forms(text):
                found = dict(self.forms(other))
                translated = found.get(form) or found.get("full") or found.get("")
                if translated:
                    self.add(words, translated, first=form == "short")
                    if "\n" in words:  # A notice of two lines is often named by its first.
                        self.add(words.split("\n")[0], translated.split("\n")[0], first=True)
                    if len(re.sub(r"\{\w+\}|[^A-Za-z]", "", words)) > 2 and "{" in words:
                        self.templates.append((words, translated))
        self.templates.sort(key=lambda entry: -len(re.sub(r"\{\w+\}", "", entry[0])))
        # In labels.yml a path of a menu ("Analyze > Display") and a section with texts of its own come beside the texts.
        self.paths, self.sections = {}, {}
        for words, translated in read_yaml(REPO / "locale_ru/labels.yml").items():
            if isinstance(translated, dict):
                self.sections[words] = translated
                self.used_in(words, translated)
            elif " > " in words:
                self.paths[words] = translated
            elif words == translated:  # not translated on the screen, whatever a text of other capitals says
                self.exact[words] = words
            else:
                self.add(words, translated)

    @staticmethod
    def used_in(section, texts):
        file = REPO / f"chapters_ru/{section}.md"
        source = file.read_text(encoding="utf-8") if file.is_file() else ""
        unused = [text for text in texts if f'"{text}"' not in source]
        if unused:
            build.fail(f"locale_ru/labels.yml: {section} does not use {', '.join(unused)}")

    @staticmethod
    def forms(entry):
        """A text of the catalogue is a string, or has a full and a short form."""
        if isinstance(entry, str):
            return [("", entry)]
        return [(form, entry[form]) for form in ("full", "short") if isinstance((entry or {}).get(form), str)]

    def add(self, words, translated, first=False):
        """`first`: keep what is there already. A full form wins over the short form of another text."""
        words, translated = words.strip(), translated.strip()
        for table, key in ((self.exact, words), (self.folded, words.lower())):
            if key and not (first and key in table):
                table[key] = translated

    def russian(self, text):
        """The Russian for a screen text, or None when it has none or is the same."""
        found = self.exact.get(text.strip()) or self.folded.get(text.strip().lower()) or self.filled(text.strip())
        return found if found and found.lower() != text.strip().lower() else None

    def filled(self, text):
        """The Russian for a text that the firmware fills in: "CH1 is off" from "CH{channel} is off"."""
        for words, translated in self.templates:
            pattern = re.sub(r"\\\{(\w+)\\\}", r"(?P<\1>.+?)", re.escape(words))
            if found := re.fullmatch(pattern, text):
                values = {name: self.exact.get(value, value) for name, value in found.groupdict().items()}
                return re.sub(r"\{(\w+)\}", lambda place: values.get(place.group(1), place.group(0)), translated)
        return None

    def both(self, text, section=None, path=()):
        """`section` and `path` (the menu's items down to this one): where the text stands, for one with several names."""
        found = self.sections.get(section, {}).get(text.strip()) or self.paths.get(" > ".join(path)) or self.russian(text)
        if not found:
            return text
        # A few texts of the catalogue hold the English already ("Язык / Language").
        return found if text.strip().lower() in found.lower() else f"{found} ({text.strip()})"


class ScpiWords:
    """The SCPI tables of tools/scpi.py in Russian (locale_ru/scpi.yml)."""

    def __init__(self):
        words = read_yaml(REPO / "locale_ru/scpi.yml")
        self.quotes = words["quotes"]
        self.phrases = [(re.compile(pattern), russian) for pattern, russian in words["phrases"]]
        self.english = []

    @staticmethod
    def plain(text):
        """A quotation as the source has it: without the markup that scpi.cell() put in."""
        return html.unescape(re.sub(r"</?code>", "`", text.replace("<wbr>", ""))).replace("\\", "")

    def quote(self, text):
        plain = self.plain(text)
        if plain in self.quotes:
            return scpi.cell(self.quotes[plain])
        if re.search(r"[A-Za-z]{2}", re.sub(r"`[^`]*`", "", plain)):
            self.english.append(plain)
        return text

    def table(self, text):
        quotes = []

        def put_away(found):
            quotes.append(found.group(1))
            return f"\0{len(quotes) - 1}\0"

        text = re.sub("“(.*?)”", put_away, text)
        for pattern, russian in self.phrases:
            text = pattern.sub(russian, text)
        # A command's name may break after a colon: whole, the longest ones make the table wider than the page.
        text = re.sub(r"^\| (`[^`|]+`) \|", lambda found: f"| {scpi.cell(found.group(1))} |", text, flags=re.M)
        # Two words of English in a row outside code: a phrase the dictionary does not have.
        bare = re.sub(r"`[^`]*`|<code>.*?</code>", "", text)
        self.english += sorted({found.strip() for found in re.findall(r"[A-Za-z][A-Za-z', ]* [a-z][A-Za-z', ]+", bare)})
        return re.sub("\0(\\d+)\0", lambda found: f"«{self.quote(quotes[int(found.group(1))])}»", text)


class RussianBook(build.Book):
    def __init__(self, board, release):
        self.labels = Labels()
        complete = read_yaml(REPO / "manual.yml")
        self.chapter_numbers, self.known, self.russian_titles = {}, set(), set()
        for part in complete["parts"]:
            for chapter in part["chapters"]:
                self.known |= {chapter["id"], *(f"{chapter['id']}/{section['id']}" for section in chapter.get("sections", []))}
                if all(board in node.get("boards", [board]) for node in (part, chapter)):
                    self.chapter_numbers[chapter["id"]] = len(self.chapter_numbers) + 1
        super().__init__(board, release)
        self.present = {chapter["id"] for part in self.manifest["parts"] for chapter in part["chapters"]
                        if chapter["id"] in self.chapter_numbers}

        self.scpi_words = ScpiWords()
        day = datetime.datetime.fromtimestamp(self.epoch, datetime.timezone.utc)
        self.context["date"] = f"{MONTHS[0][day.month - 1]} {day.year}"
        day = datetime.datetime.strptime(self.context["wiki_date"], "%d %B %Y")
        self.context["wiki_date"] = f"{day.day} {MONTHS[1][day.month - 1]} {day.year} года"

    # What the templates call.
    def menu(self, *path):
        # A line may break after an arrow and before the English name, nowhere else.
        items = [self.labels.both(item, self.section(), path[:place + 1]) for place, item in enumerate(path)]
        items = [re.sub(r" (?!\([^()]*\)$)", NO_BREAK, item) for item in items]
        return "[" + f"{NO_BREAK}› ".join(items) + "]{.menu}"

    def says(self, text):
        return super().says(self.labels.both(text, self.section()))

    def section(self):
        return re.sub(r"^chapters/|\.md$", "", self.current_file or "")

    def ref(self, target, text):
        section = target.partition("#")[0]
        if section.partition("/")[0] in self.present:
            return super().ref(target, text)
        if section not in self.known:
            build.fail(f"ref({target!r}) is not a chapter or section id of the original's manual.yml")
        return text

    def circuit(self, name, caption):
        return russian_drawing(f"circuit/{name}", super().circuit(name, caption))

    def wireless(self, name, caption):
        return russian_drawing(f"wireless/{name}", super().wireless(name, caption))

    def row_number(self, ident):
        """A figure, where the original has a word: "строка 7"."""
        return str(self.ORDINALS.index(super().row_number(ident)) + 1)

    def row_page(self, ident):
        return str(self.ORDINALS.index(super().row_page(ident)) + 1)

    def cite(self, name=None):
        text = super().cite(name).replace(". See also ", ". См. также ").replace(", third edition", ", 3-е изд.")
        text = re.sub(r"((?:: |; |также ))section (?=\S+, “)", r"\1раздел ", text)
        return re.sub(r"((?:, |: |; |также ))pages? (?=\d)", r"\1с. ", text)

    def panels_elsewhere(self):
        return re.sub(r" and (?=\[)", " и ", super().panels_elsewhere().replace(": see ", ": см. "))

    def scpi_table(self, group):
        text = self.scpi_words.table(super().scpi_table(group))
        if self.scpi_words.english:
            note(f"SCPI table {group!r}, still in English: {' | '.join(self.scpi_words.english)}")
            self.scpi_words.english = []
        return text

    # The sections made from the firmware's menus: "Настройки › Экран (Display)", "Яркость (Brightness)".
    def title(self, english):
        path = english.split(" › ")
        return " › ".join([*(self.labels.russian(item) or item for item in path[:-1]), self.labels.both(path[-1])])

    def derived(self, chapter):
        items = super().derived(chapter)
        for ident in self.ids:
            if ident.startswith(chapter["derive"] + "/") and ident not in self.russian_titles:
                self.titles[ident] = self.title(self.titles[ident])
                self.russian_titles.add(ident)
        return [(re.sub(r"^(#+) (.*)(?= \{#)", lambda found: f"{found.group(1)} {self.title(found.group(2))}", heading), template, node)
                for heading, template, node in items]

    # Numbers. Pandoc cannot count chapters when some are left out: each heading brings its number (assets/numbers.lua).
    def plan(self):
        items, chapter, section, previous, rules = [], 0, 0, 0, []
        for heading, template, node in super().plan():
            number = None
            if found := re.match(r"# .*\{#ch-([a-z0-9-]+)", heading):
                chapter, section = self.chapter_numbers[found.group(1)], 0
                number = f"{chapter}"
                # The figures are counted by the stylesheet, one chapter after another.
                if chapter != previous + 1:
                    rules.append(f"#ch-{found.group(1)} {{ counter-increment: chapter {chapter - previous}; }}")
                previous = chapter
            elif heading.startswith("## "):
                section += 1
                number = f"{chapter}.{section}"
            items.append((re.sub(r"\}$", f' number="{number}"}}', heading) if number else heading, template, node))
        self.counters = "\n".join(rules) + "\n"
        return items

    def sketches(self):
        """The sketches belong to the part this edition leaves out: no archive. The build lists what this returns."""
        return self.out / "worklist.json"

    def assemble(self, paths):
        super().assemble(paths)
        with (self.out / "assets/manual.css").open("a", encoding="utf-8") as sheet:
            sheet.write(self.counters)
        russian = read_yaml(REPO / "manual.ru.yml")
        write_yaml(self.out / "meta.yaml", {**read_yaml(self.out / "meta.yaml"),
                                            "lang": russian["lang"], "toc-title": russian["toc_title"]})


def glossary_terms(check_terms, page, board):
    """The original's check of the glossary, without its alphabet: the Russian one keeps the order of the original's
    terms, and says so. It must have as many terms as the original, and none of them twice."""
    names = []

    def numbered(found):
        names.append(build._text(found.group(2)))
        return f"{found.group(1)}{len(names):05}{found.group(3)}"

    start = page.find('id="sec-reference-glossary"')
    if start < 0:
        return
    check_terms(page[:start] + re.sub(r"(<dt[^>]*>)(.*?)(</dt>)", numbered, page[start:], flags=re.S), board)
    twice = sorted({name for name in names if names.count(name) > 1})
    if twice:
        build.fail(f"{board}: the glossary has these terms twice: {', '.join(twice)} (chapters_ru/reference/glossary.md)")
    english, russian = (len(re.findall(r"^:   ", (REPO / folder / "reference/glossary.md").read_text(encoding="utf-8"), re.M))
                        for folder in ("chapters", "chapters_ru"))
    if english != russian:
        build.fail(f"the glossary has {russian} terms in Russian and {english} in the original")


def install():
    """Point the original's build at build/ru and at RussianBook."""
    original_run = build.run

    def run(command, **kwargs):
        if command[0] == "pandoc":
            place = command.index("--number-sections")
            command = [*command[:place], "--lua-filter", str(OVERLAY / "assets/numbers.lua"), *command[place + 1:]]
        return original_run(command, **kwargs)

    build.run, build.Book = run, RussianBook
    build.glossary_terms = functools.partial(glossary_terms, build.glossary_terms)
    build.MANUAL = shots.MANUAL = OVERLAY
    shots.take = functools.partial(russian_screens, shots.take)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--formats", default="html,a4", help="comma-separated: html, a4, letter")
    parser.add_argument("--release", action="store_true", help="fail on everything a published edition may not have")
    parser.add_argument("--check", action="store_true", help="only check the text")
    arguments = parser.parse_args()
    prepare()
    pin_wiki()
    if arguments.check:
        check.REPO = OVERLAY
        sys.argv = ["check.py", "--board", BOARD, "--errors"]
        return check.main()
    install()
    build.main(["--board", BOARD, "--formats", arguments.formats, *(["--release"] if arguments.release else [])])
    return 0


if __name__ == "__main__":
    sys.exit(main())
