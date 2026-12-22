{#! fingerprint: ab5ab051b873e1d2 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/calibration_rows.cpp; src:src/application/zero_calibration.cpp; src:include/openosc/calibration/interleave_profile.hpp; src:src/application/settings_actions.cpp; src:locales/en.json; wiki:Calibration; release:v0.23.12 !#}
Задаёт разницу между двумя преобразователями, которые при чередовании по очереди обслуживают канал 1. Значение указано в кодах АЦП (см. {{ ref("settings/device/scope-calibration/gain/expected-span", "Expected span") }}). Небольшая разница между преобразователями видна на осциллограмме как мелкая «гребёнка».

::: {.callout .jargon}
**Смещение.** Постоянная разница, которая прибавляется к показанию. Здесь это то, на сколько кодов АЦП один преобразователь показывает больше другого.
:::

**Что меняется.** Смещение, которое применяется к новым захватам канала 1. Меняйте его, только если при включённом чередовании ({{ menu("Device", "Performance", "Interleave CH1") }}) на осциллограмме видна «гребёнка». {{ ref("settings/device/scope-calibration/interleave-offset/start-measurement", "Start measurement") }} находит значение за вас, а эта строка нужна, чтобы задать его вручную.

Значение — от −16,0 до +16,0 кода с шагом 0,1.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Device", "Scope calibration", "Interleave offset", "Offset") }} и нажмите {{ key("MENU") }}. Значение откроется для правки, начиная с действующего смещения.
3. Клавиши {{ key("→") }} и {{ key("←") }} меняют его на 0,1 кода, клавиши {{ key("↑") }} и {{ key("↓") }} — на столько же.
4. Нажмите {{ key("MENU") }}, чтобы закончить. Новое значение сразу применяется к новым захватам как предварительное, но ещё не сохранено. Нажатие {{ key("F4") }} во время правки возвращает прежнее значение.

После этого строка показывает действующее значение, например `-0.3 codes`.

**Чтобы сохранить предварительное значение**, выберите {{ menu("Device", "Scope calibration", "Interleave offset", "Save") }}. Чтобы отбросить его, выберите {{ menu("Device", "Scope calibration", "Interleave offset", "Cancel") }}. Несохранённое значение действует, пока вы не выберете Cancel, не загрузите калибровку заново или не перезапустите прибор.

**Что может пойти не так.** Поле ограничено значениями ±16,0 кода. Если ещё идёт калибровка нуля или усиления либо измерение смещения, экран сообщает {{ says("Finish the calibration first") }}.

{{ board.status }}
