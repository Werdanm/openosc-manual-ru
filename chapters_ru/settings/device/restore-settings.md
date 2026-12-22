{#! fingerprint: d57ed6d4e4f60a5a !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/settings/defaults.cpp; src:src/application/settings/actions.cpp; src:include/openosc/settings/preferences.hpp; src:src/application/controller.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Возвращает все настройки прибора к значениям по умолчанию и перезапускает его. Пригодится, если вы многое поменяли и хотите начать с чистого листа.

**Что меняется.** Все значения в файле настроек: экран, осциллограф, генератор, питание, язык и часовой пояс из раздела {{ ref("settings/wireless-module", "Беспроводной модуль") }}. Язык снова станет английским, часовой пояс — UTC.

**Что не меняется.** Поправки калибровки осциллографа хранятся в отдельных файлах и остаются. Ваш файл темы тоже не удаляется, но экран возвращается к встроенной теме. Чтобы снова включить свою, выберите {{ menu("Display", "Appearance", "Reload theme JSON") }}: строка {{ says("Appearance") }} — на странице {{ row_page("settings/display/appearance") }} списка {{ menu("Display") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Device", "Restore settings") }} (страница {{ row_page("settings/device/restore-settings") }} списка {{ menu("Device") }}) и нажмите {{ key("MENU") }}.
3. Экран спросит {{ says("RESTORE SETTINGS?") }}. Сначала выбрана отмена, {{ says("Cancel") }}. Нажмите {{ key("↓") }}, чтобы выбрать {{ says("Restore and restart") }}, затем {{ key("MENU") }}.
4. Подождите, пока прибор перезапустится с настройками по умолчанию.

Чтобы ничего не менять, выберите Cancel.

**Что может пойти не так.** Если в этот момент сохраняется снимок экрана, сброс отклоняется до окончания сохранения.
