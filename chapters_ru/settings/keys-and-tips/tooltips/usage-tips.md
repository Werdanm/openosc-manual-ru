{#! fingerprint: 4804b6ccee37c984 !#}
{#! sources: src:include/openosc/settings/tooltips.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Короткие подсказки о том, как пользоваться функцией. Например: {{ says("Thermocouple: set Manual junction in MENU") }}.

**Когда менять.** Выключите, когда хорошо изучите прибор и подсказки начнут мешать. Пока вы учитесь, оставьте их включёнными.

Варианты: {{ says("Off") }} и {{ says("On") }} (по умолчанию).

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Keys & tips", "Tooltips", "Usage tips") }} (строка Tooltips — на странице {{ row_page("settings/keys-and-tips/tooltips") }} списка Keys & tips) и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

Скрытая подсказка больше ни на что не влияет: действие и его результат остаются прежними. Чтобы вернуть подсказки, выберите On.
