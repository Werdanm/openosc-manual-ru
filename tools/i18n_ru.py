#!/usr/bin/env python3
"""Russian/English bilingual UI string resolver for OpenOSC manuals.

Reads locales/ru.json and locales/en.json from bve/OpenOSC (v0.23.20) and formats
menu items and screen words as: "Русское название (English)".

Usage:
  python3 tools/i18n_ru.py --fetch            # download locales from OpenOSC v0.23.20
  python3 tools/i18n_ru.py --export build/locales-bilingual.json
"""
import argparse
import json
from pathlib import Path
import urllib.request

REPO = Path(__file__).resolve().parents[1]
OPENOSC_LOCALE_REF = "v0.23.20"

# Menu/panel labels matching settings_display, settings_wireless_module, etc.,
# overriding generic colliding keys (e.g. "display" = "Отображение").
EXTRA_RU_MAP = {
    "Settings": "Настройки",
    "Display": "Экран",
    "Device": "Прибор",
    "Files and USB": "Файлы и USB",
    "Wireless Module": "Беспроводной модуль",
    "Voltage warning": "Опасное напряжение",
    "Measurement": "Измерения",
    "Analyze": "Анализ",
    "Analysis": "Анализ",
    "Trigger": "Запуск",
    "Waveform": "Форма",
    "Parameters": "Параметры",
    "Scope shortcuts": "Быстрые клавиши осциллографа",
    "Left key in menus": "Клавиша ← в меню",
    "More": "Ещё",
    "Back": "Назад",
    "Main": "Главная",
    "Setup": "Настройка",
    "Results": "Результаты",
    "Table": "Таблица",
    "Plot View": "График",
    "Gain View": "АЧХ",
    "Run Sweep": "Запуск свипа",
    "Exit Bode": "Выход из Боде",
}


def _extract_variants(value):
    """Yield string forms from a locale entry (string or {'full': ..., 'short': ...})."""
    if isinstance(value, str):
        yield "", value
    elif isinstance(value, dict):
        for sub in ("full", "short"):
            if sub in value and isinstance(value[sub], str):
                yield sub, value[sub]


class BilingualCatalog:
    """Exact-case-first, then case-insensitive English -> 'Русский (English)' formatter."""

    def __init__(self, ru_path: Path | None = None, en_path: Path | None = None):
        self.by_en_exact: dict[str, str] = {}
        self.by_en_lower: dict[str, str] = {}
        self.by_key: dict[str, dict[str, str]] = {}
        self.loaded = False

        candidates = [
            (ru_path, en_path),
            (REPO / "locales/ru.json", REPO / "locales/en.json"),
            (REPO / "openosc/locales/ru.json", REPO / "openosc/locales/en.json"),
        ]
        for ru_p, en_p in candidates:
            if ru_p and en_p and ru_p.is_file() and en_p.is_file():
                self._load(ru_p, en_p)
                break

        # Apply curated menu-label overrides so exact panel/menu names never collide
        for en_s, ru_s in EXTRA_RU_MAP.items():
            self.by_en_exact[en_s] = ru_s
            self.by_en_lower[en_s.lower()] = ru_s

    def _load(self, ru_path: Path, en_path: Path) -> None:
        ru_strings = json.loads(ru_path.read_text(encoding="utf-8")).get("strings", {})
        en_strings = json.loads(en_path.read_text(encoding="utf-8")).get("strings", {})

        for key, en_val in en_strings.items():
            ru_val = ru_strings.get(key)
            if ru_val is None:
                continue
            ru_map = dict(_extract_variants(ru_val))
            for sub, en_text in _extract_variants(en_val):
                ru_text = ru_map.get(sub) or ru_map.get("full") or ru_map.get("")
                if not ru_text:
                    continue
                en_clean = en_text.strip()
                ru_clean = ru_text.strip()
                full_key = f"{key}.{sub}" if sub else key
                self.by_key[full_key] = {"ru": ru_clean, "en": en_clean}
                if en_clean and (en_clean not in self.by_en_exact or sub in ("", "full")):
                    self.by_en_exact[en_clean] = ru_clean
                norm = en_clean.lower()
                if norm and (norm not in self.by_en_lower or sub in ("", "full")):
                    self.by_en_lower[norm] = ru_clean

        self.loaded = True

    def format_term(self, text: str) -> str:
        """Return 'Русский (English)' when a Russian translation exists and differs."""
        clean = text.strip()
        if not clean:
            return text
        ru = self.by_en_exact.get(clean) or self.by_en_lower.get(clean.lower())
        if not ru or ru.lower() == clean.lower():
            return text
        # Avoid doubling when ru.json already embeds the English name (e.g. 'Язык / Language')
        if clean.lower() in ru.lower():
            return ru
        return f"{ru} ({clean})"

    def export(self, out_path: Path) -> int:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            key: {
                "ru": pair["ru"],
                "en": pair["en"],
                "formatted": (
                    pair["ru"]
                    if pair["ru"].lower() == pair["en"].lower()
                    or pair["en"].lower() in pair["ru"].lower()
                    else f"{pair['ru']} ({pair['en']})"
                ),
            }
            for key, pair in sorted(self.by_key.items())
        }
        out_path.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        return len(payload)


def fetch_locales(ref: str = OPENOSC_LOCALE_REF) -> None:
    target = REPO / "locales"
    target.mkdir(parents=True, exist_ok=True)
    for name in ("ru.json", "en.json"):
        url = f"https://raw.githubusercontent.com/bve/OpenOSC/{ref}/locales/{name}"
        dest = target / name
        urllib.request.urlretrieve(url, dest)
        print(f"i18n_ru: downloaded {url} -> {dest.relative_to(REPO)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="download locales from bve/OpenOSC")
    parser.add_argument("--ref", default=OPENOSC_LOCALE_REF, help="OpenOSC git tag/ref")
    parser.add_argument("--export", type=Path, help="write merged bilingual JSON dictionary")
    args = parser.parse_args()

    if args.fetch:
        fetch_locales(args.ref)
    if args.export:
        cat = BilingualCatalog()
        if not cat.loaded:
            raise SystemExit("i18n_ru: locales/ru.json and locales/en.json not found (run with --fetch)")
        count = cat.export(args.export)
        print(f"i18n_ru: exported {count} bilingual entries -> {args.export}")


if __name__ == "__main__":
    main()
