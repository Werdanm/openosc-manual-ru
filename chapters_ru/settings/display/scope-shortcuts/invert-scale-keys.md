{#! fingerprint: 887499e45db4ed29 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/application/instruments/scope_keys.cpp; src:src/ui/settings/properties.cpp; wiki:Settings-Menu !#}
Меняет направление стрелок на карточке Scale осциллографа. Когда настройка включена, стрелки вверх и вправо уменьшают вольты и время на деление, то есть осциллограмма становится крупнее, а стрелки вниз и влево их увеличивают.

**Варианты.** {{ says("Off") }} (по умолчанию) и {{ says("On") }}.

**Когда менять.** Включите, если на других приборах вы привыкли, что стрелка вверх уменьшает значение.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Scope shortcuts", "Invert scale keys") }} (строка {{ menu("Scope shortcuts") }} — на странице {{ row_page("settings/display/scope-shortcuts") }} списка {{ menu("Display") }}) и нажмите {{ key("MENU") }}. Значение переключится сразу.

Когда настройка выключена, стрелки вверх и вправо увеличивают вольты и время на деление. Чтобы вернуть прежнее значение, нажмите {{ key("MENU") }} на этой строке ещё раз.
