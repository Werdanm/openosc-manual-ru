{#! sources: wiki:Recovery; src:src/recovery/catalog.cpp; src:src/recovery/screens.cpp; src:src/recovery/controller.cpp; src:src/recovery/actions.cpp; src:src/recovery/volume.cpp; src:src/recovery/backup.cpp; src:src/recovery/fat_actions.cpp; src:src/recovery/fat_screens.cpp; src:src/recovery/format.cpp; src:src/recovery/disconnect.cpp; src:src/update/image.cpp; src:include/openosc/recovery/action.hpp; README.md (Recovery); src:include/openosc/storage/block_journal.hpp; src:src/storage/block_journal.cpp; src:vendor/usb/Class/MSC/Src/usbd_msc_bot.c; release:v0.23.16; release:v0.23.20 !#}
Режим восстановления (Recovery) устанавливает прошивку, открывает накопитель как USB-диск и чинит файловую систему. Он открывается сам, если прошивка не установлена, либо при удержании {{ key("F2") }} во время включения прибора. Порядок установки через него описан в {{ ref("install/recovery", "Шаг 1: установка Recovery") }}.

::: {.callout .jargon}
**FAT.** Файловая система, хранящая файлы, папки и сведения о свободном месте. **CRC32** и **SHA-256** — контрольные суммы для проверки целостности копии файла.
:::

**Заводской блок** — первые 128 КиБ внутренней памяти процессора. В нём находятся заводской загрузчик, калибровка и настройки конкретного экземпляра; Recovery никогда туда не пишет. См. {{ ref("install/back-to-stock", "Возврат к заводской прошивке") }}.

Клавиши: {{ key("↑") }} и {{ key("↓") }} двигаются по меню, {{ key("MENU") }} выбирает пункт, {{ key("F4") }} возвращает назад. В вопросах {{ key("F2") }} выбирает левый ответ, {{ key("F3") }} — правый. Некоторые пункты записывают данные на диск, поэтому сначала {{ ref("install/empty-drive#save", "сохраните свои файлы") }} и извлеките диск.

### Главное меню

| Пункт | Значение | Что делать |
| --- | --- | --- |
| {{ says("UPDATE FIRMWARE") }} | Показывает файлы `.OSC` и `.BIN` из `/openosc/UPDATE/` и ставит выбранный. Пишет на диск. | {{ ref("install/empty-drive#save", "Сначала сохраните файлы") }}, затем см. {{ ref("install/firmware", "Шаг 2: установка прошивки") }}. |
| {{ says("VIEW CALIBRATION") }} | Просмотр заводской калибровки (только чтение). Стрелки влево/вправо меняют канал, {{ key("MENU") }} переключает десятичный/hex формат. | Ничего менять не нужно. Надпись {{ says("CRC FAILED") }} означает ошибку контрольной суммы: см. {{ ref("troubleshooting/symptoms", "Симптомы и решения") }}. |
| {{ says("BACKUP FACTORY BOOT") }} | Копирует заводской блок на диск и проверяет копию чтением. Пишет на диск. | {{ ref("install/empty-drive#save", "Сначала сохраните файлы") }}, затем см. {{ ref("install/back-to-stock", "Возврат к заводской прошивке") }}. |
| {{ says("CHECK / REPAIR FAT") }} | Проверяет файловую систему. Сама проверка только читает; исправление выполняется лишь после подтверждения. | См. {{ ref("troubleshooting/recovery-screens#check", "Проверка и восстановление накопителя") }}. |
| {{ says("START APPLICATION") }} | Запускает установленную прошивку. Спрашивает {{ says("START APPLICATION?") }} с выделенным {{ says("CANCEL") }}. | Нажмите {{ key("F3") }} для запуска. При {{ says("CANNOT START APPLICATION") }} сохраните файлы и переустановите прошивку. |
| {{ says("POWER OFF") }} | Выключает прибор. | Ничего больше. |
| {{ says("FORMAT EXTERNAL DISK") }} | Создаёт пустую файловую систему. Все файлы удаляются. | Крайняя мера: см. {{ ref("troubleshooting/recovery-screens#format", "Форматирование") }}. |

Строка состояния показывает {{ says("USB DISK AVAILABLE") }}, когда диск доступен компьютеру, и {{ says("USB DISK START FAILED") }} при ошибке. Сообщение {{ says("STORAGE NOT AVAILABLE") }} означает недоступность памяти. Красная строка {{ says("UPDATE FOLDER ERROR. RUN CHECK / REPAIR FAT.") }} указывает на проблему с `/openosc/UPDATE/`.

Над строкой состояния отображается {{ says("NOR:") }} с шестнадцатеричным ID микросхемы и её объёмом в {{ says("MIB") }} — те же значения, что в {{ menu("Settings", "Device", "Storage") }}.

### Сообщения при обновлении прошивки

| Сообщение | Значение | Что делать |
|----------------|--------------------|------------|
| {{ says("NO .OSC/.BIN FILES. COPY FROM PC.") }} | В `/openosc/UPDATE/` нет подходящих файлов. | Сохраните файлы, скопируйте образ в эту папку, извлеките диск и снова выберите {{ says("UPDATE FIRMWARE") }}. |
| {{ says("IMAGE REJECTED") }} с причиной | Файл отклонён до стирания памяти: {{ says("INVALID OPENOSC IMAGE HEADER") }} (не файл OpenOSC), {{ says("IMAGE IS FOR A DIFFERENT BOARD") }} (другая модель), {{ says("FULL FILE CRC FAILED") }} или {{ says("IMAGE FILE IS INCOMPLETE") }} (повреждён), {{ says("PACKAGE NEEDS A NEWER RECOVERY") }} (нужен более новый Recovery). | Сверьте модель и контрольную сумму на странице релиза. Для нового Recovery см. {{ ref("install/updating", "Последующие обновления") }}. Иначе сохраните файлы и скопируйте образ заново. |
| {{ says("UPDATE FAILED") }} с причиной | Сбой шага установки. {{ says("IMAGE CHANGED. SELECT IT AGAIN.") }} — файл изменился. {{ says("USB HOST STILL OWNS THE DISK") }} — диск занят компьютером. | Сохраните файлы, при необходимости скопируйте образ снова, извлеките диск и повторите. |
| {{ says("CANNOT START APPLICATION") }} с причиной | Установленная прошивка не запускается. | Сохраните файлы и переустановите прошивку ({{ ref("install/firmware", "Шаг 2: установка прошивки") }}). |
| {{ says("CANNOT DELETE UPDATE FILE") }} красным на экране {{ says("UPDATE COMPLETE. START APPLICATION?") }} | Прошивка установлена, но файл обновления остался на диске. | Нажмите {{ key("MENU") }} для запуска приложения или {{ key("F2") }} для возврата в меню; удалите файл позже с компьютера. |
| {{ says("FAT ERROR") }}, {{ says("CANNOT READ /openosc/UPDATE") }} или {{ says("CANNOT READ IMAGE DIRECTORY") }} | Не удаётся прочитать папку обновлений. | Сохраните файлы, запустите {{ says("CHECK / REPAIR FAT") }} и повторите. |

### Сообщения резервного копирования заводского блока

| Сообщение | Значение | Что делать |
|--------------------|---------------|---------------|
| {{ says("CREATE FACTORY BACKUP?") }} или {{ says("REPLACE EXISTING FACTORY BACKUP?") }} | Запрос перед записью `/openosc/BACKUP/FACTORY_BOOT_08000000.bin` и сопутствующего `.txt`. | Подтверждайте, только если старые файлы и резервная копия уже скопированы на ПК. |
| {{ says("BACKUP COMPLETE") }} | Показывает путь, размер 131072 байта и CRC32. | Нажмите {{ key("MENU") }} и скопируйте оба файла из `openosc/BACKUP/`. |
| {{ says("BACKUP FAILED") }}, {{ says("NOT ENOUGH SPACE FOR BACKUP") }} | Нужно 128 КиБ + 8 КиБ свободного места. | Скопируйте лишние файлы на ПК, удалите их с диска, извлеките диск и повторите. |
| {{ says("BACKUP FAILED") }}, {{ says("BACKUP WRITE FAILED") }}, {{ says("BACKUP READBACK FAILED") }} или {{ says("CANNOT VERIFY BACKUP FILE") }} | Копию не удалось записать или проверить чтением. | Сохраните файлы, запустите {{ says("CHECK / REPAIR FAT") }}, выполните предложенный ремонт и повторите. |
| {{ says("FAT ERROR") }}, {{ says("CANNOT CREATE /openosc/BACKUP") }} (номер FATFS) | Не удалось создать папку резервной копии. | Сохраните файлы, запустите {{ says("CHECK / REPAIR FAT") }} и повторите. |

### Проверка и восстановление накопителя

{{ place("check") }}{{ says("CHECK / REPAIR FAT") }} читает диск без записи и выдаёт один статус: {{ says("CLEAN") }}, {{ says("REPAIR AVAILABLE") }}, {{ says("REPAIR ON PC REQUIRED") }} или {{ says("FAT COPY RESTORE AVAILABLE") }}. Нажмите {{ key("MENU") }}, чтобы увидеть варианты ремонта или вернуться.

Подтверждение {{ says("REPAIR FAT?") }} исправляет записи файловой системы, а {{ says("RESTORE FAT COPY?") }} восстанавливает повреждённые сектора из резервной копии. **Обе операции пишут на диск:** сначала сохраните свои файлы на ПК. Оба подтверждения предупреждают: {{ says("KEEP POWER ON UNTIL COMPLETE.") }}

Если статус {{ says("REPAIR ON PC REQUIRED") }}, Recovery не может починить диск сам: скопируйте всё, что читается, на компьютер и форматируйте только в крайнем случае ({{ ref("troubleshooting/recovery-screens#format", "Форматирование") }}).

| Сообщение | Значение | Что делать |
| --- | --- | --- |
| {{ says("FAT REPAIR REQUIRED") }} или {{ says("FAT MOUNT FAILED") }} с {{ says("FATFS ERROR") }} | Файловой системе нужна проверка. | Сохраните файлы, запустите {{ says("CHECK / REPAIR FAT") }}, примените ремонт и повторите действие. |
| {{ says("FAT CHECK FAILED") }}, {{ says("FAT REPAIR FAILED") }} или {{ says("FAT COPY RESTORE FAILED") }} | Проверка или ремонт не завершились (причина в нижней строке). | Сохраните всё, что читается, и повторите проверку. |
| {{ says("STORAGE ERROR") }} | Не удаётся прочитать чип памяти (ниже причина или {{ says("NOR NOT AVAILABLE") }}). | Запишите сообщение и сообщите о проблеме ({{ ref("troubleshooting/symptoms#report", "Как сообщить о проблеме") }}). |
| {{ says("DISK FULL") }}, {{ says("NO SPACE FOR /openosc/") }} | Нет места для создания папки. | Скопируйте нужные файлы на ПК, удалите лишнее с диска и извлеките его. |

### Форматирование

{{ place("format") }}Форматирование удаляет все файлы на диске, включая настройки, калибровки и шрифты другого языка. Это крайняя мера.

1. Скопируйте все читаемые файлы на компьютер ({{ ref("install/empty-drive#save", "Сначала сохраните свои файлы") }}).
2. Закройте файлы, безопасно извлеките диск и дождитесь подтверждения от ОС.
3. Выберите {{ says("FORMAT EXTERNAL DISK") }} и нажмите {{ key("MENU") }}. Если появится {{ says("DISCONNECT USB DISK?") }}, нажмите {{ key("F3") }}.
4. На экране {{ says("FORMAT EXTERNAL DISK?") }} с предупреждением {{ says("ALL FILES AND USER ZERO WILL BE LOST") }} и {{ says("FACTORY / RECOVERY / APPLICATION ARE KEPT.") }} нажмите {{ key("F3") }} для форматирования или {{ key("F2") }} для отмены.
5. Дождитесь {{ says("FORMAT COMPLETE") }} и нажмите {{ key("MENU") }}. Папка `/openosc/UPDATE/` будет создана автоматически.

Ошибка {{ says("FORMAT FAILED") }} указывает причину. Прерванное форматирование оставляет в строке состояния {{ says("FORMAT INTERRUPTED. FORMAT DISK AGAIN") }} — повторите его. Диск создаётся с журналом (см. {{ ref("settings/device/storage", "Storage") }}), поэтому форматируйте его именно здесь, а не на компьютере.

### USB-диск

На компьютере вы **извлекаете** диск, а на приборе — **отключаете**.

| Сообщение | Значение | Что делать |
| --- | --- | --- |
| {{ says("DISCONNECT USB DISK?") }} | Диск всё ещё смонтирован на компьютере. | Сохраните нужное, закройте файлы, безопасно извлеките диск на ПК и нажмите {{ key("F3") }} ({{ key("F2") }} — отмена). Диск вернётся при выходе в меню. |
| {{ says("USB DISCONNECT FAILED") }}, {{ says("FINISH COPYING FILES AND RETRY.") }} | Не удалось освободить диск. | Дождитесь окончания копирования, извлеките диск на ПК и повторите. |
| {{ says("USB ERROR") }}, {{ says("CANNOT RELEASE THE DISK") }} | То же самое. | Извлеките диск на ПК и повторите. |

**Компьютер сообщает об ошибке копирования.** Не устанавливайте и не используйте этот файл. Сначала {{ ref("install/empty-drive#save", "сохраните свои файлы") }}, затем запустите {{ says("CHECK / REPAIR FAT") }}. Recovery версии OpenOSC {{ version }} корректно завершает такую запись при ошибке памяти; старые версии этого не делают, пока вы не установите соответствующий `.ZTK` ({{ ref("install/updating", "Последующие обновления") }}).
