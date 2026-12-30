{#! fingerprint: 2016fcedc2c8deda !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:src/application/interleave_calibration.cpp; src:src/instrument/scope_capture.cpp; src:include/openosc/calibration/interleave_measurement.hpp; src:src/calibration/interleave_measurement.cpp; src:locales/en.json; wiki:Calibration; wiki:Performance-Profiles !#}
Измеряет небольшую разницу между двумя преобразователями, когда канал 1 работает с чередованием. Их показания расходятся на несколько кодов АЦП, и на осциллограмме это видно как мелкая «гребёнка». Процедура находит эту разницу для текущего режима работы и сохраняет её, а прибор затем учитывает её в новых захватах канала 1. Измеряется и исправляется только разница постоянного уровня. Разница в усилении и синхронизации — это отдельная строка, {{ menu("Device", "Scope calibration", "Interleave gain & timing") }}.

Что такое коды АЦП, объяснено в строке {{ ref("settings/device/scope-calibration/gain/expected-span", "Expected span") }}.

**Строка.** Она показывает значение для текущего режима работы: {{ says("Not measured") }}, пока для него ничего не сохранено, {{ says("Measuring...") }} во время измерения, а затем само значение, например `+9.8 codes`.

**Перед началом.** Измерение запускается, только если всё настроено правильно.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки, выберите {{ menu("Device", "Performance", "Interleave CH1") }} и установите {{ says("On: CH1 alone") }} или {{ says("Auto: CH1, 10/25 ns") }}. Auto работает только в режимах 200/100, 250/125 и 280/140.
2. На осциллографе оставьте один канал 1, поставьте режим запуска Auto, выключите Roll и включите RUN. Установите и время на деление 10 или 25 нс/дел: это рекомендуется, а для чередования в режиме Auto обязательно.
3. Снимите щуп канала 1 со всех схем, сначала жало, и соедините его жало с его собственным зажимом земли.

**Измерение.**

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки, и выберите {{ menu("Device", "Scope calibration", "Interleave offset") }}.
2. Нажмите {{ key("MENU") }} на этой строке. Экран спросит {{ says("GROUND CH1?") }} и покажет {{ says("Measure interleave offset") }} и {{ says("Steady input; this clock only") }}. Сначала выбрана отмена, {{ says("Cancel") }}. Нажмите {{ key("↓") }}, чтобы выбрать измерение, затем {{ key("MENU") }}.
3. Не отключайте канал 1 от земли. Пока прибор делает четыре захвата, в строке стоит {{ says("Measuring...") }}.
4. В конце прочитайте сообщение, например `Interleave offset +9.8 saved (200 MHz)`: значение и режим работы, для которого оно измерено.

Чтобы прервать измерение, нажмите {{ key("MENU") }} на этой строке. Экран сообщит {{ says("Interleave offset cancelled") }}, и останется прежнее значение.

**Что может пойти не так.**

- {{ says("Turn Interleave CH1 on first (Performance)") }}: чередование выключено. Включите его, как описано выше.
- {{ says("Needs CH1 alone at 10/25 ns, no Roll/GEN") }}: включён канал 2. В режиме Auto возможны и другие причины: время на деление не 10 и не 25 нс/дел, включён Roll, выбран режим 360/90 или включён выход генератора с сигналом его преобразователя (это любой сигнал, кроме меандра от ШИМ: см. {{ ref("generator/level-dac", "Уровни встроенного ЦАП (ZT-703S)") }}). Первое невыполненное условие называет строка Interleave CH1. Исправьте настройки, как описано выше.
- {{ says("Factory calibration required") }}: у прибора нет пригодной заводской калибровочной записи, поэтому сохранить смещение нельзя.
- {{ says("Needs Interleave active and trigger Auto") }}: режим запуска не Auto или чередование не работает. Причиной может быть и включённый Roll: выберите время на деление быстрее {{ constant("roll.from_ms_per_div") }} мс, там его нет.
- {{ says("Finish HOLD, calibration or recording first") }}: идёт другая операция или включён HOLD.
- *Input not quiet (N codes): ground CH1*: вход неспокоен, разброс больше 10 кодов. Держите канал 1 на земле и измерьте снова.
- {{ says("Input at the ADC limit: ground CH1, not saved") }}: вход перегружен. Заземлите канал 1 и измерьте снова.
- {{ says("Interleave offset out of range: not saved") }}: измеренное смещение больше ±16 кодов.
- {{ says("No records: interleave offset not saved") }}: за пять секунд не пришло ни одного пригодного захвата.
- {{ says("Interleave offset interrupted: not saved") }}: во время измерения изменили настройку захвата или режим работы, включили HOLD, сменили режим запуска Auto или выключили чередование.
- {{ says("Cannot save interleave offset") }}: не удалось записать файл калибровки.

Во всех этих случаях остаётся прежнее сохранённое значение. Use factory zero его не меняет. Строки сброса для него на этой модели нет: чтобы изменить значение, измерьте его заново.
