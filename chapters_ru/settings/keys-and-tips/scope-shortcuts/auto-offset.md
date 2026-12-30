{#! fingerprint: 43706cc02818c989 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; src:src/application/instruments/auto_setup.cpp; src:src/acquisition/auto_setup.cpp; src:src/acquisition/auto_setup_vertical.cpp; src:src/i18n/catalog.cpp; docs/SCPI_DESKTOP.md; release:v0.23.6; locales/en.json !#}
Определяет, что автонастройка делает с линией 0 В каждого канала. Как работает автонастройка, рассказано в разделе {{ ref("scope-first/auto-setup", "Автонастройка (Auto Setup)") }}.

**Варианты.** {{ choices("settings/keys-and-tips/scope-shortcuts/auto-offset") }}. По умолчанию — {{ default("settings/keys-and-tips/scope-shortcuts/auto-offset") }}.

- {{ says("Auto") }}: автонастройка сдвигает линию 0 В канала, если так сигнал можно показать крупнее.
- {{ says("Keep 0 V") }}: линия 0 В каждого канала остаётся там, где вы её поставили. Автонастройка меняет только вольты на деление относительно этой линии. Если 0 В стоит на краю сетки или за ним, часть сигнала может остаться за её пределами.

**Когда менять.** Выберите {{ says("Keep 0 V") }}, если вы намеренно поставили линию 0 В в нужное место и не хотите, чтобы автонастройка её двигала.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Keys & tips", "Scope shortcuts", "AUTO vertical offset") }} (строка Scope shortcuts — на странице {{ row_page("settings/keys-and-tips/scope-shortcuts") }} списка Keys & tips) и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

Чтобы вернуть прежнее поведение, выберите {{ says("Auto") }}.
