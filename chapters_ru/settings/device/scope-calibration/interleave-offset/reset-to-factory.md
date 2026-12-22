{#! fingerprint: 80022b7ea33d335e !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Возвращает смещение чередования из встроенной записи этого прибора и сохраняет его. Пригодится, если ваше собственное смещение, введённое или измеренное, только ухудшило осциллограмму. Ваше значение не сохраняется: чтобы вернуть его, придётся измерить или ввести его заново.

**Что меняется.** И действующее, и сохранённое значение становятся встроенными. Файл `scope_interleave.json` записывается без собственного смещения, поэтому в строке Saved стоит {{ says("Factory") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Device", "Scope calibration", "Interleave offset", "Reset to factory") }} (страница {{ row_page("settings/device/scope-calibration/interleave-offset/reset-to-factory") }} списка {{ menu("Interleave offset") }}) и нажмите {{ key("MENU") }}.
3. Прочитайте сообщение. Если всё получилось, это {{ says("Factory interleave offset saved") }}.

**Что может пойти не так.** Если файл не удаётся записать, экран сообщает {{ says("Interleave JSON not saved; unchanged") }}, и действующее смещение не меняется.
