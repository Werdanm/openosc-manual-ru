#!/usr/bin/env python3
"""Where the printed page may break a line of code, and how wide the columns of a table are.

tools/build.py runs this over the print variant only (print.html); the web page keeps the markup as Pandoc wrote it.

Code. A command, an option, the name of a column in a file: a reader types them as they stand, so a line may end only
where nobody takes the break for part of the text. WeasyPrint 70 left to itself ends a line after any hyphen ("--" on
one line, "dump-theme" on the next) and, inside a <code> with <wbr> in it, in the middle of a word ("G", "ENerator").
So every piece of code gets its own places:

  * at a space;
  * after a comma, a bar or a slash, in a piece longer than WHOLE characters;
  * after ":", then "_", then "=" and ";", then "." and "-", and only in a piece longer than WHOLE characters that is
    also wider than the line or the column it stands in. An option (it begins with "-") is cut only when it is that wide.

A place to break is a zero-width space, a place not to break a word joiner. Neither has a glyph and WeasyPrint writes
neither into the PDF, so the text that a reader copies from the page is the text of the source.

The words of a screen text (says() in tools/build.py) are kept whole in the same way, up to SCREEN_WORD characters: it
may end a line only at a space.

And one place in running text. Unicode's rules allow no line to end between a closing quotation mark and the bracket
after it, so "START..STOP.” (waveform.cpp:430)" was one piece to WeasyPrint, longer than its column, and
it ran into the next one. A line may end there (`_QUOTED`).

A line of a code block that is longer than the page is wide goes on, after a comma or a space, on a line set further in
(`.long-line` in assets/manual.css): what is set in belongs to the line above it.

Tables. Pandoc takes the widths of a table's columns from the numbers of dashes under its head. Where a writer typed the
same number for each column, no width was chosen, and five equal columns give a lead's number as much room as the
sentence that explains it. Such a table gets the widths that need the fewest lines, when that saves at least two lines
and a twentieth of them. Widths that a writer chose stay as they are.
"""
import html
import re

WHOLE = 14            # characters: a piece of code up to this long has no place to break; a table's column grows to hold it
LINE = 60             # characters of code on a line of running text, in a list or a box too
AUTOMATIC = 36        # the same in a table whose columns WeasyPrint sizes by itself
SCREEN_WORD = 24      # a word of a screen text up to this long is never broken
BLOCK = {False: 78, True: 100}   # characters on a line of a code block, and of one with the class `wide`

# Widths in em of a table's type (0.94 of the text's 10.5 pt: `table` in assets/manual.css).
TEXT_WIDTH = 47.6     # the text of an A4 page, the narrower of the two
GUTTER = 1.0          # the space beside a column (`td`)
CODE = 0.58           # a letter of code or of a screen text: 0.63 em of a type of 0.92
CODE_BOX = 0.7        # the space at both ends of such a piece
SPACE = 0.28
# The letters of Atkinson Hyperlegible Next, bold ones a little wider: hundredths of an em.
LETTERS = {letter: width / 100 for width, letters in (
    (24, "',.:;j`|il\u2019\u2018"), (33, '!"()ft[]{}r-\u201c\u201d'), (42, "_I/\\1"), (50, "yvzscx*?k7J"), (70, "wGHNUOQ&CD#0"),
    (90, "@MmW%\u2014")) for letter in letters}
LETTER = 0.58         # every other letter

ZERO_WIDTH_SPACE, WORD_JOINER = "\u200b", "\u2060"
_WBR = re.compile(r"<wbr\s*/?>")


def _kept(piece):
    """The piece with no place to break in it: a joiner on each side of every sign that a line could end at."""
    out = piece[:1]
    for before, after in zip(piece, piece[1:]):
        out += ("" if before.isalnum() and after.isalnum() else WORD_JOINER) + after
    return out


def _cut(piece, signs):
    """The piece cut after each of the signs, but not after one that begins or ends it, nor between two of them."""
    return [part for part in re.split(rf"(?<=[^{signs}][{signs}])(?=[^{signs}])", piece) if part]


def pieces(word, limit):
    """A word of code (no space in it) cut where a line may end."""
    if len(word) <= WHOLE or (word.startswith("-") and len(word) <= limit):
        return [word]
    parts = [part for piece in _cut(word, ",|") for part in _slashes(piece)]
    for signs in (":", "_", "=;", ".\\-"):
        parts = [cut for part in parts for cut in (_cut(part, signs) if len(part) > limit else [part])]
    return parts


def _slashes(piece):
    """A path cut after its slashes. "V/div", "S/s" and "</div>" are not paths: a part of one or two letters stays."""
    parts = _cut(piece, "/")
    return parts if len(parts) > 1 and all(len(part.strip("/<>[]\"")) > 2 for part in parts) else [piece]


def marked(text, limit):
    """A line of code with its places to break, as HTML."""
    out = []
    for word in re.split(r"(\s+)", text):
        out.append(word if not word or word.isspace()
                   else ZERO_WIDTH_SPACE.join(_kept(part) for part in pieces(word, limit)))
    return html.escape("".join(out), quote=False)


def _code(match, limit):
    inside = _WBR.sub("", match.group(2))
    if "<" in inside:       # markup of another kind inside the code: left alone
        return match.group(0)
    return f"<code{match.group(1)}>{marked(html.unescape(inside), limit)}</code>"


def _screen_text(match):
    kept = [_kept(word) if len(word) <= SCREEN_WORD else word for word in html.unescape(match.group(2)).split(" ")]
    return match.group(1) + html.escape(" ".join(kept), quote=False) + match.group(3)


_CODE = re.compile(r"<code([^>]*)>(.*?)</code>", re.S)
_SCREEN_TEXT = re.compile(r'(<span class="screen-text[^"]*">)([^<]*)(</span>)')
_DRAWING = re.compile(r"(<svg\b.*?</svg>)", re.S)
_QUOTED = re.compile(r"(?<=[\u201d\u2019])(?=\s\()(?=[^<>]*<)")


def text(fragment, limit):
    """Running text or a table's cell, with room for `limit` characters of code on a line."""
    fragment = _SCREEN_TEXT.sub(_screen_text, _CODE.sub(lambda match: _code(match, limit), fragment))
    parts = _DRAWING.split(fragment)       # the words in a drawing are not running text
    return "".join(part if part.startswith("<svg") else _QUOTED.sub(ZERO_WIDTH_SPACE, part) for part in parts)


_PRE = re.compile(r"<pre([^>]*)>(.*?)</pre>", re.S)


def block(match):
    """A code block. Only a line that does not fit is touched."""
    attributes, inside = match.groups()
    limit = BLOCK["wide" in re.findall(r"[\w-]+", attributes)]
    body = re.fullmatch(r"(<code[^>]*>)?(.*?)(</code>)?", inside, re.S)
    if "<" in body.group(2):
        return match.group(0)
    out = ""
    for line in body.group(2).split("\n"):
        text = html.unescape(line)
        if len(text) > limit:       # a block of its own: it needs no line break before or after it
            out = out.removesuffix("\n") + f'<span class="long-line">{marked(text, limit)}</span>'
        else:
            out += line + "\n"
    out = out.removesuffix("\n")
    return f"<pre{attributes}>{body.group(1) or ''}{out}{body.group(3) or ''}</pre>"


# ---- the columns of a table --------------------------------------------------------------------------------------------

_TABLE = re.compile(r"<table\b[^>]*>.*?</table>", re.S)
_COLUMN = re.compile(r'<col style="width: ?(\d+)%" ?/?>')
_ROW = re.compile(r"<tr\b[^>]*>(.*?)</tr>", re.S)
_CELL = re.compile(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", re.S)
_MONO = re.compile(r'<code[^>]*>(.*?)</code>|<span class="screen-text[^"]*">(.*?)</span>', re.S)
_TAG = re.compile(r"<[^>]+>")


def words(cell):
    """The words of a cell as widths: (the width, whether a space stands before it)."""
    found, place = [], 0

    def plain(fragment):
        fragment = re.sub(r"<svg\b.*?</svg>", "nnnn", fragment, flags=re.S)       # a formula
        fragment = re.sub(r'(<a [^>]*class="xref"[^>]*>.*?)</a>', r"\1 (page 000)", fragment, flags=re.S)
        fragment = html.unescape(_TAG.sub("", _WBR.sub(ZERO_WIDTH_SPACE, fragment)))
        for space, word in re.findall(rf"([ \t\n]*)([^ \t\n{ZERO_WIDTH_SPACE}]+)", fragment):
            found.append((sum(LETTERS.get(letter, LETTER) for letter in word), bool(space) or not found))
        return fragment[-1:].isspace()

    spaced = True
    for match in _MONO.finditer(cell):
        before = cell[place:match.start()]
        spaced = plain(before) if before else spaced
        text = html.unescape(_TAG.sub("", match.group(1) if match.group(1) is not None else match.group(2)))
        parts = [part for word in text.split() for part in ([word] if match.group(1) is None else pieces(word, AUTOMATIC))]
        for index, part in enumerate(parts):
            found.append((len(part) * CODE + CODE_BOX / len(parts), spaced or index > 0))
        place, spaced = match.end(), False
    plain(cell[place:])
    return found


def lines(cell, width):
    """How many lines the words need in a column this wide."""
    count, used = 1, 0.0
    for size, space in cell:
        if used and used + space * SPACE + size > width:
            count, used = count + 1, 0.0
        used += size + (space * SPACE if used else 0)
        while used > width:
            count, used = count + 1, used - width
    return count


def widths(rows, given):
    """The widths, in per cent, that need the fewest lines, found by moving width from one column to another as long as
    that helps. Returns (the widths, the lines before, the lines after)."""
    columns, seen = range(len(given)), {}
    longest = [max((size for row in rows for size, _ in row[column]), default=1) for column in columns]

    def cost(shares):
        total, extra = 0, 0.0
        for column in columns:
            if (column, shares[column]) not in seen:
                room = shares[column] * TEXT_WIDTH / 100 - GUTTER
                seen[column, shares[column]] = ([lines(row[column], max(room, 1)) for row in rows],
                                                max(0.0, 1.06 * longest[column] - room))
            extra += seen[column, shares[column]][1]
        counted = [seen[column, shares[column]][0] for column in columns]
        total = sum(max(row) for row in zip(*counted))
        # A word wider than its column counts like some lines more: WeasyPrint makes that column as wide as the word and
        # takes the room from the others. Among equals: fewer lines in all, then the widths nearest to equal.
        return (total + 3 * extra, sum(map(sum, counted)), max(shares) - min(shares)), total

    shares = list(given)
    best, before = cost(shares)
    after = before
    while True:
        found = None
        for source in columns:
            for target in columns:
                for step in (1, 2, 3, 5, 8, 13, 21):
                    if source == target or shares[source] - step < 4:
                        continue
                    trial = list(shares)
                    trial[source] -= step
                    trial[target] += step
                    value, total = cost(trial)
                    if value < best:
                        best, after, found = value, total, trial
        if not found:
            return shares, before, after
        shares = found


def table(match):
    whole_table = match.group(0)
    given = [int(width) for width in _COLUMN.findall(whole_table)]
    if given:
        rows = [_CELL.findall(row) for row in _ROW.findall(whole_table)]
        whole = all(len(row) == len(given) for row in rows)
        if whole and len(given) > 1 and max(given) - min(given) <= 1 and not re.search("colspan|<img", whole_table):
            shares, before, after = widths([[words(cell) for cell in row] for row in rows], given)
            if before - after >= max(2, before / 20):
                given = shares
                new = iter(shares)
                whole_table = _COLUMN.sub(lambda _: f'<col style="width: {next(new)}%" />', whole_table)
        if whole:
            limits = [max(8, int(((share * TEXT_WIDTH / 100) - GUTTER - CODE_BOX) / CODE)) for share in given]

            def row(found):
                column = iter(limits)
                return _CELL.sub(lambda cell: text(cell.group(0), next(column)), found.group(0))
            return _ROW.sub(row, whole_table)
    return text(whole_table, AUTOMATIC)


def set_breaks(page):
    """The print page with every place to break set. Code blocks, tables and running text have different room."""
    place = page.find("<body")
    out = [page[:place]]
    for match in re.finditer(r"<pre\b.*?</pre>|<table\b.*?</table>", page, re.S):
        if match.start() < place:
            continue
        out.append(text(page[place:match.start()], LINE))
        found = match.group(0)
        out.append(_PRE.sub(block, found) if found.startswith("<pre") else _TABLE.sub(table, found))
        place = match.end()
    return "".join(out) + text(page[place:], LINE)
