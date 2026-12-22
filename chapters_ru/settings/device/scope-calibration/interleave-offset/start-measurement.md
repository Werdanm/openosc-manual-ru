{#! fingerprint: 08dbc7fae87a1e2b !#}
{#! open: ZT-706S, Interleave offset > Start measurement: neither 'Measuring...' nor 'Interleave offset saved' was seen in the one run (from the source), and the firmware version of that run was not recorded. The row 'Auto, active' was seen on its own later (board observed.interleave_auto, 2026-12-09, 0.23.19). No picture. !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:src/application/interleave_calibration.cpp; src:src/instrument/scope_capture.cpp; src:include/openosc/acquisition/interleave.hpp; src:include/openosc/calibration/interleave_measurement.hpp; src:src/calibration/interleave_measurement.cpp; src:src/instrument/data_access.cpp; locales/en.json; docs/SCPI_DESKTOP.md; release:v0.23.12; board:observed.performance_page, observed.interleave_offset_page, observed.interleave_offset_measured (our photographs of one ZT-706S, 2026-12-08) !#}
Сама находит смещение между двумя преобразователями по заземлённому каналу 1 и сохраняет его. Задавать значение вручную заранее не нужно.

В примечаниях к выпуску проекта сказано, что это проверено на ZT-703S. Мы видели одно измерение на одном ZT-706S при 10 нс/дел, со щупом 10:1 на канале 1: после подтверждения Offset, In force и Saved показывали {{ board.observed.interleave_offset_measured.saved }}, а до этого в Offset и In force стояло {{ board.observed.interleave_offset_measured.before }}, в Saved — {{ says("Factory") }}. У вашего прибора значение будет своё.

**Перед началом.** Измерение запускается, только если всё настроено правильно, а в строке {{ ref("settings/device/performance/interleave-ch1", "Interleave CH1") }} стоит {{ says("Auto, active") }} (или {{ says("On, active") }}, если вы выбрали On).

1. Отсоедините канал 1 от всех схем и соедините жало щупа с его собственным крокодилом земли.
2. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки. В строке {{ menu("Device", "Performance", "Run mode") }} установите **280/140**: выберите в списке `CPU 280 MHz  ADC 140`, после этого в строке будет `280 MHz`. Эта модель измеряет смещение только в этом режиме. См. {{ ref("settings/device/performance/run-mode", "Run mode") }}.
3. Убедитесь, что в строке {{ menu("Device", "Performance", "Interleave CH1") }} не стоит {{ says("Off") }}. По умолчанию там {{ says("Auto: factory rules") }}.
4. На осциллографе выключите канал 2, поставьте режим запуска Auto, выключите Roll и оставьте осциллограф работать, не в HOLD.
5. В варианте {{ says("Auto: factory rules") }} установите время на деление 10 или 25 нс/дел.
6. Снова удерживайте {{ key("MENU") }}, чтобы открыть Настройки, и посмотрите на строку {{ menu("Device", "Performance", "Interleave CH1") }}. Если там `waits:`, слова после двоеточия называют первое невыполненное условие. Исправьте его и проверьте строку ещё раз.

**Измерение.**

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки, и выберите {{ menu("Device", "Scope calibration", "Interleave offset", "Start measurement") }}.
2. Нажмите {{ key("MENU") }}. Экран спросит {{ says("GROUND CH1?") }}. Сначала выбрана отмена, {{ says("Cancel") }}. Нажмите {{ key("↓") }}, чтобы выбрать {{ says("Measure interleave offset") }}, затем {{ key("MENU") }}.
3. Не отключайте канал 1 от земли. Пока прибор делает четыре захвата, в строке стоит {{ says("Measuring...") }}.
4. В конце появится {{ says("Interleave offset saved") }}. Новое значение уже действует, и его показывают строки {{ ref("settings/device/scope-calibration/interleave-offset/in-force", "In force") }} и {{ ref("settings/device/scope-calibration/interleave-offset/saved", "Saved") }}. Нажимать Save не нужно.

Чтобы прервать измерение, снова нажмите {{ key("MENU") }} на этой строке. Экран сообщит {{ says("Interleave offset cancelled") }}, и останется прежнее значение.

Если вы пользуетесь прибором с компьютером, верните потом режим 200/100: в 280/140 данные по USB не передаются.

**Что может пойти не так.** Во всех этих случаях остаётся прежнее значение.

- {{ says("Turn Interleave CH1 on first (Performance)") }}: в строке Interleave CH1 стоит Off.
- Сообщение, которое заканчивается на `280 MHz`: выбран другой режим работы. Выберите 280/140.
- {{ says("Needs CH1 alone at 10/25 ns, no Roll/GEN") }}: включён канал 2. В режиме Auto возможны и другие причины: время на деление не 10 и не 25 нс/дел или включён Roll. Что именно, говорит строка Interleave CH1. GEN в сообщении относится к ZT-703S. На ZT-706S настройки генератора ни при чём: он выполнен отдельным модулем и захвату не мешает. На одном ZT-706S при более медленной развёртке в строке стояло `{{ board.observed.performance_page.interleave_ch1 }}`, и Start measurement ответила этим сообщением.
- {{ says("Needs Interleave active and trigger Auto") }}: режим запуска не Auto или включён Roll. При времени на деление быстрее {{ constant("roll.from_ms_per_div") }} мс режима Roll нет.
- {{ says("Finish HOLD, calibration or recording first") }}: включён HOLD или идёт другая операция.
- {{ says("Factory calibration required") }}: у прибора нет пригодной заводской калибровочной записи.
- *Input not quiet (N codes): ground CH1*: вход неспокоен. Заземлите канал 1 и измерьте снова.
- {{ says("Input at the ADC limit: ground CH1, not saved") }}: вход перегружен. Заземлите канал 1 и измерьте снова.
- {{ says("Interleave offset out of range: not saved") }}: смещение больше ±16 кодов.
- {{ says("No records: interleave offset not saved") }}: за пять секунд не пришло ни одного пригодного захвата.
- {{ says("Interleave offset interrupted: not saved") }}: во время измерения изменилась настройка или была нажата клавиша HOLD.
- {{ says("Cannot save interleave offset") }}: не удалось записать файл калибровки.
