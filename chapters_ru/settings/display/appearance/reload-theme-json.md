{#! fingerprint: cb8187aed9a480a9 !#}
{#! sources: src:src/application/settings/actions.cpp; src:src/application/pending_saves.cpp; src:include/openosc/storage/layout.hpp; src:locales/en.json; wiki:Settings-Menu !#}
Заново читает тему — цвета и расположение элементов экранов — из файла /openosc/UI/theme.json на приборе. Нужна после правки этого файла на компьютере: прибор применит ваши цвета без перезапуска.

**Когда использовать.** После изменения файла темы или чтобы вернуться к своей теме после {{ menu("Display", "Appearance", "Use built-in theme") }}. Сначала измените файл на компьютере: к моменту выбора этой строки новый файл уже должен лежать в памяти прибора.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Appearance", "Reload theme JSON") }} (строка {{ menu("Appearance") }} — на странице {{ row_page("settings/display/appearance") }} списка {{ menu("Display") }}) и нажмите {{ key("MENU") }}.
3. Прочитайте сообщение на экране.

Когда тема загружена, на экране появляется {{ says("Theme loaded") }}. Если ради загрузки пришлось отбросить несохранённые изменения графика, сообщение другое: {{ says("Theme loaded; plot changes discarded") }}.

**Что может пойти не так.** Если файл повреждён, прибор переименовывает его, например в `theme.bad.0001.json`, а в `theme.json` оказывается предыдущая копия или встроенные значения. Об этом говорит сообщение, например {{ says("Bad theme archived; previous copy restored") }} или {{ says("Bad theme archived; defaults restored") }}. Исправьте файл, сохраните его в памяти прибора под именем `theme.json` и выберите эту строку ещё раз.

Как вернуться к встроенному оформлению, описано в строке {{ menu("Display", "Appearance", "Use built-in theme") }}.
