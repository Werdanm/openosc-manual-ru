{#! fingerprint: 8af59a6c34b1882a !#}
{#! sources: src:src/application/instruments/analyze_keys.cpp; src:include/openosc/settings/scope_appearance.hpp; src:include/openosc/settings/instrument_preferences.hpp; src:src/application/instruments/theme_keys.cpp; src:locales/en.json; wiki:Settings-Menu; screenshot scope-colors-2 !#}
Задаёт цвета экрана осциллографа: фона, панелей, текста, сетки, каждого канала, математического луча, опорной осциллограммы, курсоров, метки запуска и показаний. Строка открывает панель {{ says("COLORS") }}.

**Варианты.** {{ says("Scheme") }} задаёт исходный набор цветов: {{ says("Current") }} (по умолчанию, цвета действующей {{ ref("settings/display/appearance/theme", "темы") }}), {{ says("High contrast") }}, {{ says("Daylight") }} и {{ says("Amber") }}. {{ says("Element") }} выбирает одну часть экрана. Затем {{ says("Color") }} задаёт цвет этой части: {{ says("Default") }} оставляет цвет схемы, а остальные варианты — это шестнадцать цветов от White до Paper. Потом строками {{ says("Red") }}, {{ says("Green") }} и {{ says("Blue") }} задаётся, из скольких долей красного, зелёного и синего смешан выбранный цвет.

**Что может пойти не так.** Плохо различимый цвет можно вернуть обратно. {{ says("Reset element") }} отменяет ваше изменение выбранного элемента, а {{ says("Reset all") }} отменяет все изменённые вами цвета. Схема остаётся такой, какой вы её выбрали.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Appearance", "Scope colors") }} (строка {{ says("Appearance") }} — на странице {{ row_page("settings/display/appearance") }} списка {{ menu("Display") }}) и нажмите {{ key("MENU") }}. Откроется панель {{ says("COLORS") }}.
3. Выберите {{ says("Element") }}, нажмите {{ key("MENU") }} и укажите часть экрана.
4. Выберите {{ says("Color") }}, нажмите {{ key("MENU") }} и укажите цвет. Экран изменится сразу.

Чтобы сохранить то, что вы видите, как тему, спуститесь к строке {{ says("Save colors as new theme") }} под {{ says("Reset all") }} на второй странице панели и нажмите {{ key("MENU") }}. Что при этом получается, рассказано в разделе {{ ref("settings/display/appearance/theme", "Сохраните цвета осциллографа как тему") }}.

{{ shot("scope-colors-2", "Вторая страница панели ЦВЕТА с единственной строкой сохранения цветов как новой темы.") }}

Чтобы выйти из панели, нажмите {{ key("F4") }}.
