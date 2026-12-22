{#! fingerprint: 8fb57a23a711011c !#}
{#! sources: src:include/openosc/settings/tooltips.hpp; src:src/ui/settings/properties.cpp; src:src/application/settings/actions.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Короткое сообщение о том, почему действие отклонено. Например, {{ says("Select Scope first") }} появляется, если начать калибровку, когда осциллограф не выбран.

**Когда менять.** Выключите, если эти сообщения отвлекают. Действие всё равно будет отклонено, просто прибор не назовёт причину.

Варианты: {{ says("Off") }} и {{ says("On") }} (по умолчанию).

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Tooltips", "Action unavailable") }} (строка {{ menu("Tooltips") }} — на странице {{ row_page("settings/display/tooltips") }} списка {{ menu("Display") }}) и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

Чтобы вернуть сообщения, выберите On.
