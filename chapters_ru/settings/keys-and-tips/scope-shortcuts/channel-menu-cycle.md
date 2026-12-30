{#! fingerprint: 30287082b0bbe707 !#}
{#! sources: src:src/application/instruments/scope_editor_keys.cpp; src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; wiki:Settings-Menu; wiki:Controls !#}
Позволяет менять настройку канала коротким нажатием {{ key("MENU") }}, не открывая её список. Когда это включено (On), короткое нажатие {{ key("MENU") }} в меню канала на строке Channel, Coupling, Type или Probe переводит эту строку на следующий вариант. Для щупа напряжения перебираются самые частые коэффициенты 1:1, 10:1 и 100:1, а для токовых клещей — три их масштаба.

**Когда менять.** Включите, если часто меняете каналы, связь по входу или коэффициент щупа и хотите делать это одной клавишей.

**Варианты.** {{ says("Off") }} (по умолчанию) и {{ says("On") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Keys & tips", "Scope shortcuts", "MENU cycles channel settings") }} (строка {{ says("Scope shortcuts") }} — на странице {{ row_page("settings/keys-and-tips/scope-shortcuts") }} списка {{ menu("Keys & tips") }}) и нажмите {{ key("MENU") }}. Строка сразу переключится на другой вариант.

Чтобы вернуть прежнее, нажмите на этой строке {{ key("MENU") }} ещё раз.
