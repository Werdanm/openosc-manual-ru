{#! fingerprint: 698e875fc67e56a9 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/zero_calibration.cpp; src:src/instrument/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Записывает действующее смещение чередования в файл калибровки. После этого сохранённое и действующее значения совпадают, и значение остаётся после перезапуска.

**Что меняется.** Файл `scope_interleave.json`. Больше ничего.

**Когда использовать.** Когда вы задали смещение в строке {{ menu("Device", "Scope calibration", "Interleave offset", "Offset") }} и проверили осциллограмму.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Device", "Scope calibration", "Interleave offset", "Save") }} (страница {{ row_page("settings/device/scope-calibration/interleave-offset/save") }} списка {{ menu("Interleave offset") }}) и нажмите {{ key("MENU") }}.
3. Прочитайте сообщение. Когда файл записан, это {{ says("Interleave offset saved") }}.

**Что может пойти не так.** Если файл не удаётся записать, экран сообщает {{ says("Interleave JSON not saved; unchanged") }}, и сохранённое значение остаётся прежним.
