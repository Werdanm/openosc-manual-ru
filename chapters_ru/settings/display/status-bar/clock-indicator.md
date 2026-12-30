{#! fingerprint: a27c03a669ed4f62 !#}
{#! sources: src:include/openosc/ui/components/profile_glyph.hpp; src:src/ui/application_view.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/settings/preferences.hpp; wiki:Settings-Menu; wiki:Performance-Profiles !#}
Добавляет в верхнюю строку осциллографа букву текущего режима работы: L — 200/100, B — 250/125, M — 280/140, H — 360/90. Что это за режимы, описано в строке {{ menu("Device", "Performance", "Run mode") }}.

**Когда менять.** Включите, если часто переключаете режимы и хотите видеть текущий, не открывая меню.

Варианты: {{ says("Off") }} (по умолчанию) и {{ says("On") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Display", "Status bar", "Clock indicator") }} и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к {{ says("On") }} или {{ says("Off") }}.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

Чтобы убрать букву, выберите Off.
