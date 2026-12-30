{#! fingerprint: 4bdc6525349c9175 !#}
{#! sources: src:src/application/instruments/meter_keys.cpp; src:include/openosc/settings/instrument_preferences.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Задаёт, как выглядит экран мультиметра. Строка открывает страницу {{ says("Appearance") }} собственного меню мультиметра — ту же, до которой можно добраться, нажав {{ key("MENU") }} на мультиметре.

**Строки.**

- {{ says("Base colors") }}: Dark (по умолчанию), Amber или Paper.
- {{ says("Base digits") }}: начертание цифр, {{ choices("panel/meter/measurement/meter-base-digits") }}. По умолчанию IBM. Panaplex и Nixie показаны в разделе {{ ref("dmm-tools/analog", "Аналоговый циферблат") }}.
- {{ says("Customize") }}: отдельная страница. На ней — набор настроек (Custom, по умолчанию, или Hybrid), каждый элемент экрана со своим цветом, шрифтом и стилем, а также сбросы.
- {{ says("Reading digits size") }}: Normal или Large (по умолчанию). Large занимает всю ширину экрана, а единица стоит над цифрами. Normal оставляет единицу в одной строке с цифрами. Это меняет только цифровое показание: аналоговый циферблат в любом случае показывает число и единицу по центру.
- {{ says("Layout") }}: отдельная страница. Она задаёт порядок блоков на экране мультиметра: на аналоговой лицевой панели — шкала, измерения, показание и кнопки, на цифровых — показание, измерения и кнопки.
- {{ says("Bar graph") }} и {{ says("Bar scale unit") }}: каждая строка — переключатель. Bar scale unit по умолчанию On и показывает единицу после последнего числа шкалы индикатора.

**Когда менять.** Выберите Base colors или Base digits, если показание плохо видно в комнате, где вы работаете.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Appearance", "DMM appearance") }} (строка {{ says("Appearance") }} — на странице {{ row_page("settings/display/appearance") }} списка {{ menu("Display") }}) и нажмите {{ key("MENU") }}. Откроется список строк, перечисленных выше.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужной строке и нажмите {{ key("MENU") }}.

Чтобы вернуться, нажмите {{ key("F4") }}.
