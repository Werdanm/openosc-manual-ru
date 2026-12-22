{#! fingerprint: 07b0edfad6ab9989 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu; wiki:Controls !#}
Определяет, что открывается при удержании клавиши F4 на экране осциллограмм. Каждый вариант открывает панель или строку, где можно посмотреть её настройки.

**Варианты.**

- {{ says("Cursor settings") }} (по умолчанию).
- {{ says("Measurements") }}.
- {{ says("Acquisition") }}: панель Acquisition на строке времени на деление. Частота дискретизации там видна, но задать её в этой панели нельзя.
- {{ says("Record memory") }}: та же панель Acquisition на строке объёма памяти.
- {{ says("Interleave CH1") }}: открывает в Настройках {{ menu("Device", "Performance") }} на строке чередования АЦП. Вариант есть только на моделях с этой настройкой; у обеих моделей из этого руководства она есть.

**Когда менять.** Выберите панель, которую открываете чаще всего. Оставьте Cursor settings, если измеряете курсорами.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Scope shortcuts", "F4 hold") }} (строка {{ menu("Scope shortcuts") }} — на странице {{ row_page("settings/display/scope-shortcuts") }} списка {{ menu("Display") }}) и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

В варианте Cursor settings нажатие {{ key("F4") }} возвращает на экран осциллографа, причём выбран первый включённый курсор. Чтобы вернуть этот вариант, выберите Cursor settings.
