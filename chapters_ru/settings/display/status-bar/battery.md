{#! fingerprint: d07c2654c55cf2f4 !#}
{#! sources: src:src/ui/components/battery_indicator.cpp; src:include/openosc/ui/components/battery_indicator.hpp; src:include/openosc/power/battery.hpp; src:include/openosc/settings/preferences.hpp; src:locales/en.json; wiki:Settings-Menu !#}
Определяет, как в верхней строке показан заряд батареи: значком с делениями, оценкой напряжения или оценкой заряда в процентах.

**Когда менять.** Выберите Volts или Percent, если нужно число. Оставьте Icon, если достаточно взглянуть, сколько примерно осталось.

Варианты: {{ says("Icon") }} (по умолчанию), {{ says("Volts") }} и {{ says("Percent") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Status bar", "Battery") }} и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

**Что показывает каждый вариант.**

- {{ says("Icon") }}: деления внутри значка батареи. Во время зарядки на значке стоит плюс, а деления пусты.
- {{ says("Volts") }}: оценка напряжения батареи с двумя знаками после запятой.
- {{ says("Percent") }}: оценка заряда. 100 % показывается начиная с расчётных 4,12 В.

Пока прибор заряжается от блока питания, в режимах Volts и Percent вместо числа стоит CHG. Число вернётся, когда зарядное устройство сообщит, что батарея заряжена.

Это именно оценка. Подогнать её под образцовое напряжение можно строками {{ menu("Device", "Power", "Battery correction", "Battery gain") }} и {{ menu("Device", "Power", "Battery correction", "Battery offset") }}.

{{ ref("settings/display/status-bar/battery-color", "Battery color") }} — отдельная строка на той же странице. Она задаёт цвет только числа; значок и предупреждение о низком заряде сохраняют свои цвета.

Чтобы вернуть исходный вид, выберите Icon.
