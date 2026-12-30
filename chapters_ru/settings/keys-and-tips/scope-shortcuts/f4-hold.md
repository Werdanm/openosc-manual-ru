{#! fingerprint: 6a91d716e73940bf !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu; wiki:Controls !#}
Определяет, что делает удержание клавиши F4 на экране осциллограмм. Большинство вариантов открывают панель или страницу. Четыре действуют сразу, ничего не спрашивая.

**Варианты.** Те же двенадцать, что и для F1: {{ says("Probe / MATH") }}, {{ says("AC/DC / MATH") }}, {{ says("Home view") }}, {{ says("Reset zoom & pan") }}, {{ says("Pretrigger + Level 50%") }}, {{ says("Cursor settings") }}, {{ says("Measurements") }}, {{ says("Acquisition") }}, {{ says("Record memory") }}, {{ says("Recorder") }}, {{ says("Interleave CH1") }} и {{ says("Decoder") }}. Что делает каждый, описано в разделе {{ ref("settings/keys-and-tips/scope-shortcuts/f1-hold", "F1 hold") }}, там же сказано, какие четыре действуют сразу.

По умолчанию — {{ says("Cursor settings") }}.

**Когда менять.** Выберите то, чем пользуетесь чаще всего. Оставьте Cursor settings, если измеряете курсорами.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Keys & tips", "Scope shortcuts", "F4 hold") }} (строка Scope shortcuts — на странице {{ row_page("settings/keys-and-tips/scope-shortcuts") }} списка Keys & tips) и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

В варианте Cursor settings нажатие {{ key("F4") }} возвращает на экран осциллографа, причём выбран первый включённый курсор. Чтобы вернуть этот вариант, выберите Cursor settings.
