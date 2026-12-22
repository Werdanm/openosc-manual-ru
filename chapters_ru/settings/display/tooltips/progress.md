{#! fingerprint: d1fc03a39fe66164 !#}
{#! sources: src:include/openosc/settings/tooltips.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Сообщение о том, что операция ещё идёт, например {{ says("Saving waveform...") }}.

**Когда менять.** Выключите, если не хотите видеть сообщение во время сохранения или измерения. Операция всё равно продолжится.

Варианты: {{ says("Off") }} и {{ says("On") }} (по умолчанию).

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Tooltips", "Progress") }} (строка {{ menu("Tooltips") }} — на странице {{ row_page("settings/display/tooltips") }} списка {{ menu("Display") }}) и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

Чтобы вернуть сообщения, выберите On.
