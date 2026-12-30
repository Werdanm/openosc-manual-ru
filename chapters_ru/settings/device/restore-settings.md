{#! fingerprint: d57ed6d4e4f60a5a !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/settings/defaults.cpp; src:src/application/settings/actions.cpp; src:include/openosc/settings/preferences.hpp; src:src/application/controller.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Возвращает все настройки прибора к значениям по умолчанию и перезапускает его. Пригодится, если вы многое поменяли и хотите начать с чистого листа.

**Что меняется.** Все значения в файле настроек: экран, осциллограф, генератор, питание, язык и часовой пояс из раздела {{ ref("settings/wireless-module", "Беспроводной модуль") }}. Язык снова станет английским, часовой пояс — UTC. Прибор забывает и то, какой ваш файл осциллограммы загружать при запуске; сам файл остаётся на диске.

**Что не меняется.** Поправки калибровки осциллографа хранятся в отдельных файлах и остаются. Ваш файл темы тоже не удаляется, но экран возвращается к встроенной теме. Чтобы снова включить файл своей темы, откройте {{ menu("Display", "Appearance", "Theme") }} (страница {{ row_page("settings/display/appearance") }} списка Display) и выберите {{ says("Reload theme JSON") }} — последнюю строку списка, как описано в разделе {{ ref("settings/display/appearance/theme", "Тема") }}.

1. Отсоедините сигнальный провод генератора от схемы.{% if board.id == "zt706s" %} Пока прибор запускается, на выходе генератора на мгновение может появиться меандр около 5 В: {{ ref("settings/device/power/generator/generator-at-startup", "Генератор при включении") }}.{% endif %} После запуска {{ ref("settings/device/power/generator/generator-reference", "Опорный сигнал 1 кГц") }} снова включён (On), даже если вы его выключали.
2. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
3. Выберите {{ menu("Device", "Restore settings") }} (страница {{ row_page("settings/device/restore-settings") }} своего списка) и нажмите {{ key("MENU") }}.
4. Экран спросит {{ says("RESTORE SETTINGS?") }}. Сначала выбрана отмена, {{ says("Cancel") }}. Нажмите {{ key("↓") }}, чтобы выбрать {{ says("Restore and restart") }}, затем {{ key("MENU") }}.
5. Подождите, пока прибор перезапустится с настройками по умолчанию.

Чтобы ничего не менять, выберите Cancel.

**Что может пойти не так.** Если в этот момент сохраняется снимок экрана, сброс отклоняется до окончания сохранения.
