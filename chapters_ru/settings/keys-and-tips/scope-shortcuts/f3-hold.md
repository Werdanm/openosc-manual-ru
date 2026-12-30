{#! fingerprint: 54c6407a368af797 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/application/instruments/scope_keys.cpp; src:src/ui/settings/key_guide.cpp; src:src/ui/settings/properties.cpp; wiki:Settings-Menu; wiki:Controls !#}
Определяет, что делает удержание клавиши F3 на экране осциллограмм.

**Варианты.** Те же двенадцать, что и для F1: {{ says("Probe / MATH") }}, {{ says("AC/DC / MATH") }}, {{ says("Home view") }}, {{ says("Reset zoom & pan") }}, {{ says("Pretrigger + Level 50%") }}, {{ says("Cursor settings") }}, {{ says("Measurements") }}, {{ says("Acquisition") }}, {{ says("Record memory") }}, {{ says("Recorder") }}, {{ says("Interleave CH1") }} и {{ says("Decoder") }}. Что делает каждый из них, сказано в разделе {{ ref("settings/keys-and-tips/scope-shortcuts/f1-hold", "Удержание F1") }}.

По умолчанию выбрано {{ says("Pretrigger + Level 50%") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Keys & tips", "Scope shortcuts", "F3 hold") }} (строка {{ says("Scope shortcuts") }} — на странице {{ row_page("settings/keys-and-tips/scope-shortcuts") }} списка {{ menu("Keys & tips") }}) и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

Чтобы воспользоваться действием, удерживайте {{ key("F3") }} на экране осциллографа.

Чтобы вернуть прежнее поведение, выберите {{ says("Pretrigger + Level 50%") }}.
