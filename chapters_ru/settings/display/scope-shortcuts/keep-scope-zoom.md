{#! fingerprint: 1de336b28de87d97 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/application/instruments/scope_keys.cpp; src:src/ui/settings/properties.cpp; wiki:Settings-Menu !#}
Определяет, сохраняется ли увеличение по горизонтали после успешной автонастройки и после смены времени на деление при включённом HOLD.

**Варианты.** {{ says("Off") }} (по умолчанию) и {{ says("On") }}.

- Off: увеличение возвращается к 1x.
- On: увеличение по горизонтали сохраняется. Автонастройка всё равно возвращает окно просмотра к точке запуска.

**Когда менять.** Включите, если увеличили часть сигнала и хотите менять время на деление, не теряя это место.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Scope shortcuts", "Keep zoom") }} (строка {{ menu("Scope shortcuts") }} — на странице {{ row_page("settings/display/scope-shortcuts") }} списка {{ menu("Display") }}) и нажмите {{ key("MENU") }}. Значение переключится сразу.

Чтобы вернуть прежнее значение, нажмите {{ key("MENU") }} на этой строке ещё раз.
