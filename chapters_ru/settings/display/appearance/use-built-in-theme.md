{#! fingerprint: cd8ab0171be40ade !#}
{#! sources: src:src/application/instruments/layout_keys.cpp; src:src/application/settings/actions.cpp; src:include/openosc/storage/layout.hpp; wiki:Settings-Menu !#}
Возвращает экранам оформление, с которым поставляется прошивка. Это действие: достаточно одного нажатия.

**Что меняется.** Цвета и расположение элементов экранов. Ваш файл темы /openosc/UI/theme.json не удаляется. Верхняя строка страницы Appearance после этого показывает {{ says("Theme: Built-in") }}. Чтобы снова включить свою тему, выберите {{ menu("Display", "Appearance", "Reload theme JSON") }}: строка покажет {{ says("Theme: Custom JSON") }}.

**Когда использовать.** Когда из-за вашей темы экран плохо читается или файл темы загрузился не так, как вы хотели.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Appearance", "Use built-in theme") }} (строка {{ menu("Appearance") }} — на странице {{ row_page("settings/display/appearance") }} списка {{ menu("Display") }}) и нажмите {{ key("MENU") }}.
3. Экраны сразу перерисуются во встроенном оформлении.

Если встроенная тема уже включена, ничего не произойдёт.
