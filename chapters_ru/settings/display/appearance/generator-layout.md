{#! fingerprint: ffd6af795c73b3b9 !#}
{#! sources: src:src/application/instruments/layout_keys.cpp; src:include/openosc/settings/preferences.hpp; src:locales/en.json; wiki:Controls; wiki:Settings-Menu !#}
Здесь не выбирают значение: строка открывает панель GENERATOR LAYOUT, где задаётся порядок блоков на экране генератора — частоты, изображения сигнала и кнопок. По умолчанию они идут именно в этом порядке.

**Когда менять.** Когда хотите видеть вверху экрана генератора то, чем пользуетесь чаще всего.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Appearance", "Generator layout") }} и нажмите {{ key("MENU") }}. Appearance находится на странице {{ row_page("settings/display/appearance") }} списка Display, а Generator layout — на странице {{ row_page("settings/display/appearance/generator-layout") }} списка Appearance ({{ key("↓") }}). Откроется панель {{ says("GENERATOR LAYOUT") }}. Её строки — это места на экране: Position 1 и так далее.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному месту и нажмите {{ key("MENU") }}. Блоки откроются списком.
4. Клавишами {{ key("↑") }} и {{ key("↓") }} выберите блок для этого места и нажмите {{ key("MENU") }}. Остальные блоки сдвинутся.

Каждое изменение сохраняется сразу, и экран генератора перерисовывается в новом порядке. Нажмите {{ key("F4") }}, чтобы выйти из панели.

**Что может пойти не так.** Неудачный порядок легко исправить: просто выберите блоки заново.
