{#! fingerprint: 857b289a9a44e266 !#}
{#! sources: src:include/openosc/settings/tooltips.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Сообщение о том, что операция завершилась как положено, например {{ says("Trigger centered") }} или что файл сохранён.

**Когда менять.** Выключите, если подтверждение вам не нужно. Сами операции будут завершаться так же.

Варианты: {{ says("Off") }} и {{ says("On") }} (по умолчанию).

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Tooltips", "Completions") }} (строка {{ menu("Tooltips") }} — на странице {{ row_page("settings/display/tooltips") }} списка {{ menu("Display") }}) и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

Чтобы вернуть сообщения, выберите On.
