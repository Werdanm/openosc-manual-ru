# План перевода `openosc-manual-main` на русский язык (только ZT-703S)

> **Состояние на издание 0.24.7-2** (прошивка v0.24.7): перевод полный — 23 главы (1–15 и 31–38), 244 `.md`-файла в `chapters_ru/`. Новые главы: «Запись измерения во времени» (15) и «Плагины» (33). Правила и термины ниже действуют; числа, номера глав и поглавный план относятся к первому переводу и оставлены как история. Как переносить изменения оригинала — в [SYNC_UPSTREAM.md](SYNC_UPSTREAM.md).

## Результат проверки исходников

| Показатель | Значение |
| --- | --- |
| Всего `.md`-файлов в `chapters/` | **304** |
| Пропущено: *Electronics from the beginning* (главы 15–29) | **154** файла (не переводим) |
| Пропущено: главы только для ZT-706S (`opening`, `inside`, `faults`) | **32** файла (не переводим) |
| Внутри глав ZT-703S: секции только для ZT-706S (`boards: [zt706s]`) | **6** файлов (не переводим) |
| **Итоговый объём перевода для ZT-703S** | **21 глава · 112 `.md`-файлов · 669,9 KB · 115 735 слов** |
| **Переведено в `openosc-manual-main/chapters_ru/`** | **112 / 112 (100,0 %)** — Этапы 1–7 (все 21 глава: 1–14, 30–36) перенесены в отдельную папку `chapters_ru/` для обновлений без конфликтов *(включая 71 подстраницу `settings/*/*`; инструкция в `SYNC_UPSTREAM.md`)* |

> **Примечание о веб-приложении**: ранее собранное интерактивное веб-приложение содержит *краткий адаптированный конспект* 21 главы на русском, но **не** полный дословный перевод 112 `.md`-файлов из `openosc-manual-main/chapters_ru/`.

### Файлы `boards: [zt706s]` внутри общих глав (исключаем из перевода)

- `chapters/generator/level-module.md` (оставляем `level-dac.md` — только ZT-703S)
- `chapters/mods/wireless-holes.md`
- `chapters/mods/wireless-supply.md`
- `chapters/mods/wireless-route.md`
- `chapters/mods/wireless-fit.md`
- `chapters/mods/wireless-switch-on.md`

---

## Этап 0. Подготовка сборки и шаблонов ✅ ВЫПОЛНЕНО

Устройство сборки и список русских файлов — в [SYNC_UPSTREAM.md](SYNC_UPSTREAM.md).

### Правило сохранения Jinja2-макросов при переводе `.md`

Во всех файлах `chapters/**/*.md` **оставлять на английском** идентификаторы и аргументы макросов:
`{{ key("...") }}`, `{{ menu("...") }}`, `{{ says("...") }}`, `{{ ref("id", "Переведённый текст") }}`, `{{ shot("...") }}`, `{{ place("...") }}`, `{{ row_number("...") }}`, `{{ row_after("...") }}`, `{{ board.label }}`, `{{ version }}`, а также директивы `{#! sources: ... !#}` и классы `::: {.callout .safety}`.

Условия `{% if board.id == ... %}` сохраняются все, и русская фраза должна быть верной в каждой ветке.

### Правила текста

- Простой живой русский для новичка, на «вы». Термин поясняется там, где он пояснён в оригинале.
- Предупреждения о безопасности и оговорки «на приборе мы этого не проверяли» передаются без смягчений.
- В прозе десятичная запятая и русские единицы (0,5 В, 20 мкс, 5 %); показания экрана, `код` и формулы — как в оригинале.
- Абзац пишется одной строкой. Кавычки «ёлочки», тире « — », буква ё.
- Подписи к снимкам цитируют **русский** экран, буква в букву, включая сокращения («Ур. 50%», «Холодный спай»).
- Текст ссылки равен заголовку, на который она ведёт; внутри фразы его можно склонять.
- Сообщения плагинов и Recovery прошивка не переводит: они остаются английскими, смысл поясняется рядом.
- Глоссарий идёт в порядке английских терминов, статья называется `Русский термин (English)`.

### Устойчивые термины

| English | По-русски |
| --- | --- |
| trace | луч |
| probe, probe tip, ground clip | щуп, остриё щупа, зажим земли (не «крокодил») |
| test lead; signal / ground lead (генератор) | щуп, провод; сигнальный / земляной провод |
| common, mains | общая точка, сеть |
| V/div, time/div | вольты на деление, время на деление |
| trigger, holdoff, pretrigger | запуск, удержание, предзапуск |
| record, capture, Roll | запись, снимок, прокрутка |
| sweep, burst | свип, пачка |
| current clamp, current loop | токовые клещи, токовая петля |
| eye diagram, waterfall, waveform clone | глаз-диаграмма, водопад, клон сигнала |
| Recorder, plugin | Регистратор, плагин |
| drive, Storage (строка меню) | диск прибора, накопитель |
| Wireless Module, Development Mode | беспроводной модуль, режим разработки |

Остальные надписи берутся из `locales/ru.json` прошивки. Известная неровность: *range* в меню — «предел», а в тексте мультиметра местами «диапазон».

---

## Поглавный план перевода (21 глава · 112 файлов · 115 735 слов)

### Этап 1. Введение и безопасность (главы 1–4 · 22 файла · 17 596 слов) ✅ ВЫПОЛНЕНО

- [x] **Глава 1 — `welcome` (Welcome)** · 4 файла · 10,8 KB · 1 754 слова
  - [x] `index.md` (400w)
  - [x] `what-you-have.md` (374w)
  - [x] `how-to-read.md` (265w)
  - [x] `this-model.md` (715w)
- [x] **Глава 2 — `safety` (Stay safe)** · 6 файлов · 39,3 KB · 6 845 слов
  - [x] `index.md` (135w)
  - [x] `limits.md` (1 669w)
  - [x] `mains.md` (863w)
  - [x] `usb-not-isolated.md` (1 010w)
  - [x] `current-jacks.md` (1 548w)
  - [x] `battery.md` (1 620w)
- [x] **Глава 3 — `tour` (A tour of the instrument)** · 5 файлов · 26,1 KB · 4 525 слов
  - [x] `keys.md` (900w)
  - [x] `jacks.md` (1 246w)
  - [x] `screen.md` (973w)
  - [x] `panels.md` (902w)
  - [x] `power.md` (504w)
- [x] **Глава 4 — `install` (Installing OpenOSC)** · 7 файлов · 26,9 KB · 4 472 слова
  - [x] `index.md` (187w)
  - [x] `before.md` (724w)
  - [x] `recovery.md` (660w)
  - [x] `firmware.md` (653w)
  - [x] `empty-drive.md` (868w)
  - [x] `updating.md` (740w)
  - [x] `back-to-stock.md` (640w)

### Этап 2. Мультиметр (главы 5–7 · 25 файлов · 23 941 слово) ✅ ВЫПОЛНЕНО

- [x] **Глава 5 — `dmm-first` (Your first measurements)** · 6 файлов · 23,4 KB · 4 218 слов
  - [x] `index.md` (70w)
  - [x] `battery.md` (739w)
  - [x] `resistor.md` (873w)
  - [x] `continuity.md` (1 035w)
  - [x] `continuity-tests.md` (238w)
  - [x] `which-jack.md` (1 263w)
- [x] **Глава 6 — `dmm-functions` (Every multimeter function)** · 12 файлов · 69,8 KB · 12 183 слова
  - [x] `index.md` (179w)
  - [x] `dc-voltage.md` (1 246w)
  - [x] `across.md` (1 202w)
  - [x] `across-semiconductors.md` (939w)
  - [x] `ac-voltage.md` (1 634w)
  - [x] `millivolts.md` (1 047w)
  - [x] `resistance.md` (851w)
  - [x] `continuity-diode.md` (1 302w)
  - [x] `capacitance.md` (990w)
  - [x] `current.md` (1 032w)
  - [x] `current-reading.md` (470w)
  - [x] `temperature.md` (1 291w)
- [x] **Глава 7 — `dmm-tools` (Getting more from a reading)** · 7 файлов · 44,1 KB · 7 540 слов
  - [x] `ranges.md` (951w)
  - [x] `hold.md` (1 110w)
  - [x] `voltage-warning.md` (976w)
  - [x] `relative.md` (722w)
  - [x] `statistics.md` (1 583w)
  - [x] `analog.md` (998w)
  - [x] `logging.md` (1 200w)

### Этап 3. Осциллограф: основы и запуск (главы 8–11 · 21 файл · 17 015 слов) ✅ ВЫПОЛНЕНО

- [x] **Глава 8 — `scope-first` (Your first waveform)** · 6 файлов · 30,0 KB · 5 168 слов
  - [x] `index.md` (124w)
  - [x] `what-it-shows.md` (870w)
  - [x] `first-signal.md` (1 183w)
  - [x] `auto-setup.md` (1 050w)
  - [x] `run-stop.md` (559w)
  - [x] `probe.md` (1 382w)
- [x] **Глава 9 — `scope-controls` (Controlling the picture)** · 5 файлов · 25,6 KB · 4 564 слова
  - [x] `vertical.md` (919w)
  - [x] `horizontal.md` (866w)
  - [x] `zoom-pan.md` (888w)
  - [x] `roll.md` (862w)
  - [x] `performance.md` (1 029w)
- [x] **Глава 10 — `scope-trigger` (Making the picture stand still)** · 5 файлов · 21,6 KB · 3 754 слова
  - [x] `index.md` (216w)
  - [x] `edge.md` (863w)
  - [x] `modes.md` (977w)
  - [x] `pretrigger.md` (630w)
  - [x] `advanced.md` (1 068w)
- [x] **Глава 11 — `scope-measure` (Measuring with the oscilloscope)** · 5 файлов · 20,3 KB · 3 529 слов
  - [x] `readouts.md` (713w)
  - [x] `cursors.md` (568w)
  - [x] `counter.md` (476w)
  - [x] `math-fft.md` (1 281w)
  - [x] `xy-reference.md` (491w)

### Этап 4. Декодеры, Боде и генератор (главы 12–14 · 11 файлов · 14 236 слов) ✅ ВЫПОЛНЕНО

- [x] **Глава 12 — `scope-decode` (Reading digital buses)** · 4 файла · 32,5 KB · 5 704 слова
  - [x] `what-decoding.md` (1 065w)
  - [x] `uart.md` (1 218w)
  - [x] `i2c-spi.md` (704w)
  - [x] `others.md` (2 717w)
- [x] **Глава 13 — `scope-bode` (The Bode analyzer)** · 2 файла · 17,4 KB · 3 129 слов
  - [x] `what-for.md` (707w)
  - [x] `run.md` (2 422w)
- [x] **Глава 14 — `generator` (Making signals)** · 5 файлов · 30,2 KB · 5 403 слова *(пропущен `level-module.md` — только 706S)*
  - [x] `what-for.md` (1 340w)
  - [x] `waveforms.md` (1 033w)
  - [x] `level-dac.md` (837w) — **только ZT-703S**
  - [x] `background.md` (1 067w)
  - [x] `awg.md` (1 126w)

### *(Пропуск: главы 15–29 — Electronics from the beginning · 154 файла)*

### Этап 5. Файлы, компьютер, настройки и калибровка (главы 30–33 · 15 файлов · 12 522 слова) ✅ ВЫПОЛНЕНО

- [x] **Глава 30 — `files` (Screenshots and saved data)** · 2 файла · 12,2 KB · 2 079 слов
  - [x] `screenshots.md` (1 076w)
  - [x] `captures.md` (1 003w)
- [x] **Глава 31 — `computer` (Connecting to a computer)** · 7 файлов · 24,8 KB · 4 071 слово
  - [x] `usb-modes.md` (913w)
  - [x] `remote.md` (901w)
  - [x] `remote-commands.md` (455w)
  - [x] `remote-system.md` (636w)
  - [x] `remote-scope.md` (399w)
  - [x] `remote-meter-generator.md` (379w)
  - [x] `remote-decoder.md` (388w)
- [x] **Глава 32 — `settings` (Settings)** · 3 файла · 11,1 KB · 1 815 слов *(и 71 подстраница строк меню: `display`, `files-and-usb`, `device`)*
  - [x] `index.md` (136w)
  - [x] `language.md` (317w)
  - [x] `wireless-module.md` (1 362w)
- [x] **Глава 33 — `calibration` (Calibration)** · 3 файла · 27,8 KB · 4 557 слов
  - [x] `check.md` (1 457w)
  - [x] `when.md` (771w)
  - [x] `how.md` (2 329w)

### Этап 6. Доработки и устранение неисправностей (главы 34–35 · 13 файлов · 15 249 слов) ✅ ВЫПОЛНЕНО

- [x] **Глава 34 — `mods` (Modifying the hardware)** · 11 файлов · 60,5 KB · 10 671 слово *(пропущены 5 файлов 706S: `wireless-holes/supply/route/fit/switch-on.md`)*
  - [x] `index.md` (844w)
  - [x] `wireless.md` (897w)
  - [x] `wireless-wires.md` (992w)
  - [x] `wireless-load.md` (1 007w)
  - [x] `wireless-first.md` (950w)
  - [x] `wireless-pins.md` (1 234w)
  - [x] `wireless-programmer.md` (872w)
  - [x] `charger.md` (1 033w)
  - [x] `charger-work.md` (969w)
  - [x] `flash.md` (659w)
  - [x] `flash-change.md` (1 214w)
- [x] **Глава 35 — `troubleshooting` (Troubleshooting)** · 2 файла · 27,9 KB · 4 578 слов
  - [x] `symptoms.md` (2 488w)
  - [x] `recovery-screens.md` (2 090w)

### Этап 7. Справочник (глава 36 · 5 файлов · 15 176 слов) ✅ ВЫПОЛНЕНО

- [x] **Глава 36 — `reference` (Reference)** · 5 файлов · 87,6 KB · 15 176 слов
  - [x] `specifications.md` (2 053w)
  - [x] `key-sheet.md` (512w)
  - [x] `menu-map.md` (665w) *(деревья генерируются из прошивки)*
  - [x] `glossary.md` (11 194w) *(все термины сохранены и переведены в формате `Русский термин (English)`, включая условные блоки Jinja2 и перекрёстные ссылки)*
  - [x] `licence.md` (752w)

---

## Финальная проверка перед коммитом / CI

1. Запустить `python3 tools/build_ru.py --check` — ни одной ошибки в `key()`, `says()`, `ref()`.
2. Запустить `python3 tools/build_ru.py --release` — проверить, что HTML и A4 PDF собираются с кириллицей, скриншотами с русским интерфейсом и нумерацией **1–15, 31–38** (без сдвига 31 → 16).
3. Проверить в браузере и PDF перенос длинных двуязычных строк меню (`Русское название (English)`).
4. Сверить русские снимки с описаниями и подписями. Полный порядок проверки — в [SYNC_UPSTREAM.md](SYNC_UPSTREAM.md).
