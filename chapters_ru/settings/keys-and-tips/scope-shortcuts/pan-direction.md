{#! fingerprint: 5f44951adfc1e856 !#}
{#! sources: src:src/ui/settings/properties.cpp; src:include/openosc/settings/preferences.hpp; src:locales/en.json; wiki:Settings-Menu; wiki:Controls !#}
Определяет, что на осциллографе двигают стрелки влево и вправо: окно просмотра вдоль записи или саму осциллограмму.

**Когда менять.** Оставьте Move view, если стрелки двигают изображение привычным для вас образом. Если направление кажется обратным, попробуйте Move waveform.

Варианты: {{ says("Move view") }} (по умолчанию) и {{ says("Move waveform") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Keys & tips", "Scope shortcuts", "Pan direction") }} и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

Выбор действует сразу.

Чтобы вернуть прежнее направление, выберите Move view.
