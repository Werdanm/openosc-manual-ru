{#! fingerprint: 6c76b297abf098c6 !#}
{#! sources: src:src/ui/components/battery_indicator.cpp; src:include/openosc/settings/preferences.hpp; src:src/application/settings_actions.cpp; src:src/ui/settings/properties.cpp; wiki:Settings-Menu !#}
Задаёт цвет показания батареи в верхней строке. Меняется только число, которое показано, когда в {{ menu("Display", "Status bar", "Battery") }} выбрано {{ says("Volts") }} или {{ says("Percent") }}. При {{ says("Icon") }} числа нет, поэтому эта строка ничего на экране не меняет.

**Что не меняется.** Значок, плюс, который виден, пока прибор заряжается, и предупреждение о низком заряде сохраняют свой вид. Предупреждение о низком заряде всегда важнее этой строки.

**Варианты.** {{ says("Default") }} (по умолчанию) оставляет тот цвет, которым на экране пишется текст. Остальные шестнадцать вариантов — это цвета от White до Paper: White, Silver, Gray, Graphite, Black, Navy, Amber, Orange, Yellow, Red, Green, Cyan, Sky, Blue, Violet и Paper.

**Когда менять.** Выберите цвет, который хорошо читается на вашем экране. Выберите {{ says("Default") }}, чтобы использовался цвет самого текста экрана.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Status bar", "Battery color") }} (строка {{ says("Status bar") }} — на странице {{ row_page("settings/display/status-bar") }} списка {{ menu("Display") }}) и нажмите {{ key("MENU") }}. Цвета откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному цвету.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его. Число сразу изменит цвет.

Чтобы вернуть прежний вид, выберите {{ says("Default") }}.
