{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (First-time USB installation; Wiring; ESP32-S3 SuperMini on the ZT703S and ZT706S); src:src/esp32/README.md (the table of release files; Build and install; Use from the instrument); src:src/esp32/main/network_identity.cpp (the password rule); src:src/esp32/main/portal_page.hpp (the Access point password form); src:src/application/companion/menu.cpp (the AP password row); src:include/openosc/companion/protocol.hpp (the default password); wiki:USB-and-Remote-Mode (the instrument's USB port is not isolated) !#}
{#! open: We have not loaded a Wireless Module. Both esptool forms below are the sources' own. They disagree on the esptool version and on the command's spelling, and we have run neither. !#}
{% if board.inside is defined %}**Мы не прошивали модуль.**{% else %}**Мы не вскрывали ZT-703S и не прошивали модуль.** Таблица состояния проекта указывает, что модуль C3 был аппаратно протестирован на ZT-703S, а сборка для ZT-706S только проверена (`wiki:Hardware-Mods`). Ни один из шагов ниже не зависит от модели прибора.{% endif %} Ниже изложена процедура самого проекта из вики и README. Для обоих приборов используется один и тот же образ для выбранного чипа (`src/esp32/README.md`, строка 3) — файл выбирается именно по чипу.

**Главное правило: прошивайте модуль отдельно.** Загружайте прошивку через собственный USB-разъём модуля до того, как припаяете к нему хотя бы один провод. После подключения к прибору разъём USB модуля должен оставаться пустым. Причина объяснена в {{ ref("mods/wireless-first", "Первый запуск модуля отдельно") }}.

### Что потребуется

- Компьютер и USB-кабель с передачей данных для модуля (кабель только для зарядки не определит модуль).
- Python 3.10 или новее и утилита **esptool**, записывающая образ во флеш-память чипа (`wiki:Mod-ESP32-C3-Wireless-Module`, шаг 3 первичной установки).
- Архив из релиза для вашего чипа: `OpenOSC-ESP32-S3-v{{ version }}.zip` для ESP32-S3 SuperMini или `OpenOSC-ESP32-C3-v{{ version }}.zip` для ESP32-C3 SuperMini (`src/esp32/README.md`, строки 5–8). Скачайте его со страницы релиза v{{ version }}.
- Файл первичной установки внутри архива: `esp32s3-addon-v{{ version }}.bin` для S3 или `esp32c3-addon-v{{ version }}.bin` для C3 (`src/esp32/README.md`, строки 53–55). Он содержит загрузчик, таблицу разделов, программу модуля и его Recovery. Два других файла нужны для последующих обновлений.

Модуль принимает только файлы приложения и Recovery, собранные для его собственного чипа (`src/esp32/README.md`, строка 10).

Файл `.OSC` самого прибора берётся из того же релиза, что и ZIP модуля: обновлять обе прошивки нужно совместно (`wiki:Mod-ESP32-C3-Wireless-Module`, What you need; `src/esp32/README.md`, строка 29).

### Вход в загрузчик и запись файла

Обычно модуль запускает основную программу. Чтобы записать новую, его нужно перевести в **загрузчик (bootloader)**:

1. Подключите модуль отдельно к компьютеру через его собственный USB-порт.
2. Зажмите кнопку **BOOT** (в вики указаны выводы **GPIO0** на S3 и **GPIO9** на C3).
3. Удерживая BOOT, коротко нажмите и отпустите **RESET**, затем отпустите **BOOT**.
4. Найдите последовательный порт модуля: в вики приведены примеры `/dev/ttyACM0` для Linux и `COM3` для Windows. Используйте порт, который показал ваш компьютер.
5. Запустите esptool по одному из вариантов ниже — он пишет образ по адресу `0x0`.

Источники приводят две разные формы команды — используйте ту, что соответствует установленной версии esptool.

**Вариант 1, из вики (esptool 5).** Команда для C3 с виртуальным окружением:

```
python3 -m venv .venv
.venv/bin/python -m pip install "esptool>=5,<6"
.venv/bin/python -m esptool --chip esp32c3 --port /dev/ttyACM0 --before no-reset write-flash 0x0 "esp32c3-addon-v{{ version }}.bin"
```

Для Windows вики даёт те же шаги в PowerShell с `py -3`, `.\.venv\Scripts\python.exe` и `COM3`. Для S3 готового блока нет, указано лишь использовать `--chip esp32s3` и прошивать образ по адресу `0x0` — то есть подставить `--chip esp32s3`, порт S3 и файл S3.

**Вариант 2, из README (esptool 4.x).** Подставьте имя файла из релиза вместо пути сборки:

```
esptool.py --chip esp32s3 --port <port> write_flash 0x0 esp32s3-addon-v{{ version }}.bin
```

Для C3 команда аналогична с `--chip esp32c3` и `esp32c3-addon-v{{ version }}.bin` (`src/esp32/README.md`, строки 63–66).

Оба варианта записывают полный начальный образ. Режим флеш-памяти указывать вручную не нужно: он уже задан в файле (DIO, 80 МГц, 4 МиБ; `src/esp32/README.md`, строка 68).

Когда esptool завершит запись и проверку, отпустите BOOT (если ещё держите) и коротко нажмите RESET. Модуль может сразу уснуть и исчезнуть из списка USB-устройств, пока прибор его не разбудит (`wiki:Mod-ESP32-C3-Wireless-Module`, шаг 4).

О проверке результата, пароле по умолчанию и сне модуля рассказано в {{ ref("mods/wireless-first", "Первый запуск модуля отдельно") }}. Назначение и ограничения модуля — в {{ ref("mods/wireless", "Беспроводной модуль: что потребуется") }}.
