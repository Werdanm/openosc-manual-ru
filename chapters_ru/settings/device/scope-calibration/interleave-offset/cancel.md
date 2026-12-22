{#! fingerprint: 0f843de3f7fbd074 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Отбрасывает предварительное смещение чередования. Снова действует сохранённое значение, в файл ничего не записывается.

**Когда использовать.** Если вы изменили строку Offset и решили не сохранять изменение.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Device", "Scope calibration", "Interleave offset", "Cancel") }} (страница {{ row_page("settings/device/scope-calibration/interleave-offset/cancel") }} списка {{ menu("Interleave offset") }}) и нажмите {{ key("MENU") }}.
3. Прочитайте сообщение: {{ says("Saved interleave offset in force") }}.
