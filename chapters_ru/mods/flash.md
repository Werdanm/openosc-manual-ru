{#! sources: wiki:Mod-Larger-NOR-Flash (the whole page, last changed 22 November 2026); wiki:Hardware-Mods (the status table); wiki:Recovery (Hold F2; FORMAT EXTERNAL DISK); wiki:Files-on-the-Device; src:src/storage/nor_probe.cpp (the chip's ID, SFDP, sizes, refusals); src:src/storage/spi_bus.cpp (the bus the chip is on, and its select line); src:include/openosc/storage/layout.hpp (the folders on the chip); src:include/openosc/plugin/catalog.hpp (PLUGINS); src:include/openosc/storage/font_pack_file.hpp (FONTS); src:src/recovery/fat_screens.cpp (the format screen); src:src/main.cpp (F2 at switch-on); board:inside (pins, for the processor's leads) !#}
Проект отмечает, что эта работа ещё продолжается: автор тестирует чип на 64 МБ, и «этот раздел будет обновлён по результатам» (`wiki:Mod-Larger-NOR-Flash`, последнее изменение от 22 ноября 2026 года).

Порядок замены описан в {{ ref("mods/flash-change", "Замена микросхемы памяти") }}.

### Что хранится в микросхеме

Прибор хранит файлы во внешней микросхеме **NOR flash** объёмом 16 МиБ ($1\text{ МиБ} = 1024 \times 1024$ байт). NOR flash сохраняет данные без питания, стирается секторами по 4 КиБ и подключена к процессору по шине **SPI**.

Все файлы OpenOSC на этой микросхеме лежат в одной папке, `/openosc`. В папках внутри неё — обновления (`UPDATE`), копия заводского загрузчика (`BACKUP`), настройки (`SETTINGS`), резервная копия настроек (`SETCOPY`), тема интерфейса (`UI`), калибровки (`CALIBRATION`), скриншоты (`SCREENSHOTS`), сохранённые осциллограммы (`CAPTURES`), декодированные события (`DECODE`), прогоны Боде (`FRA`), произвольные сигналы генератора (`AWG`), журналы (`LOGS`), плагины (`PLUGINS`) и буквы некоторых языков (`FONTS`) (`include/openosc/storage/layout.hpp`; `wiki:Files-on-the-Device`). Используется файловая система FAT.

Прошивка, Recovery и заводская калибровка на этой микросхеме **не** хранятся: они остаются во внутренней флеш-памяти процессора, поэтому прибор запускается даже с пустой микросхемой.

### Какие микросхемы принимает прошивка

При каждом старте прошивка считывает **JEDEC ID** чипа (три байта: код производителя, тип памяти, объём как степень двойки) и при наличии читает таблицу **SFDP** (`src/storage/nor_probe.cpp`, строки 21–55 и 57–74).

Чип принимается в следующих случаях:

- **С таблицей SFDP:** объём от 4 МиБ до 256 МиБ и поддержка стирания сектора 4 КиБ (команда `0x20`), а если таблица называет размер страницы, то 256 байт.
- **Без таблицы SFDP:** код производителя `EF`, `C8`, `C2`, `20`, `1C` или `85`, тип памяти `20`, `40` или `60`, код объёма от `16` до `1C` (hex), что даёт от 4 МиБ до 256 МиБ.
- **Свыше 16 МиБ (в обоих случаях):** прошивка переключает чип в 4-байтовую адресацию только для производителей из списка выше. Любой другой производитель отклоняется сообщением **UNVERIFIED NOR 4 BYTE MODE** (`src/storage/nor_probe.cpp`, строки 75–83).

Любой неподходящий чип отклоняется с ошибкой **UNSUPPORTED NOR ID OR GEOMETRY** или **UNSUPPORTED SFDP GEOMETRY** (`src/storage/nor_probe.cpp`, строки 68–72).

### Текущий статус

Таблица доработок проекта указывает статус «Testing a 64 MB version» (`wiki:Hardware-Mods`). Мы не проверяли микросхемы большего объёма: перечисленные выше проверки прошивки определяют лишь, какие чипы она *принимает*, а не гарантируют их безупречную работу.
