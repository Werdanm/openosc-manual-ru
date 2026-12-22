{#! fingerprint: 1401af1b0a10558f !#}
{#! open: ZT-706S, Interleave CH1 row: 'Auto, active' was seen once (board observed.interleave_auto, 2026-12-09). That this model never reads 'active uncal.' is from the source; 'On, active' and the 'waits:' words other than '10/25 ns' have not been seen on an instrument. !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/acquisition/interleave.hpp; src:src/instrument/scope_capture.cpp; wiki:Performance-Profiles; board:observed.interleave_auto, observed.on_firmware !#}
Чередование (interleave) вдвое ускоряет дискретизацию канала 1. В осциллографе два преобразователя (АЦП), которые превращают сигнал в числа. При включённом чередовании оба по очереди обслуживают канал 1.

::: {.callout .jargon}
**АЦП.** Аналого-цифровой преобразователь: часть прибора, которая превращает напряжение в число. Каждый преобразователь берёт свои отсчёты, а чередование объединяет их.
:::

Чередование работает, только пока канал 2 выключен. Если он включён, строка показывает, что ждёт этого.

**Когда менять.** Включите, если нужно подробнее рассмотреть быстрый сигнал на одном канале 1. Для обычной работы с двумя каналами оставьте выключенным.

Варианты: {{ says("Off") }}, {{ says("On: CH1 alone") }} и {% if board.id == "zt706s" %}{{ says("Auto: factory rules") }}{% else %}{{ says("Auto: CH1, 10/25 ns") }}{% endif %}. По умолчанию — {% if board.id == "zt706s" %}Auto{% else %}Off{% endif %}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Device", "Performance", "Interleave CH1") }} и нажмите {{ key("MENU") }}.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

**Подробнее о вариантах.**

- **Off.** Канал 1, как обычно, работает со своим одним преобразователем.
- **On: CH1 alone.** Чередование включается всегда, когда канал 1 — единственный включённый. Работает в любом режиме (Run mode) и при любом времени на деление, в том числе в Roll.
- **Auto.** Прибор решает сам. {% if board.id == "zt706s" %}Он включает чередование, когда канал 1 работает один при 10 или 25 нс/дел в режиме 280/140 (в строке Run mode стоит `280 MHz`). В режиме Roll и во время внутренних захватов Auto ждёт. Генератор на этой модели чередованию не мешает.
{% else %}Он включает чередование, когда канал 1 работает один при 10 или 25 нс/дел в режимах 200/100 и 280/140. Auto ждёт в режиме Roll, во время внутренних захватов и пока включён выход генератора с сигналом, который формирует его преобразователь, а не ШИМ.
{% endif +%}

Наибольшая частота дискретизации — 200 MS/s в режиме 200/100, 280 MS/s в 280/140 и 180 MS/s в 360/90. При более медленной развёртке она, как обычно, ниже.

Строка показывает, что действует сейчас, и начинается с режима: `On` или `Auto`. `On, active` означает, что
{% if board.id == "zt706s" %}
чередование работает. Если какое-то условие не выполнено, строка показывает `On, waits:` и называет его, например `On, waits: CH2 on`. В режиме Auto точно так же: `Auto, active` или `Auto, waits:`.
{% if board.observed is defined and board.observed.interleave_auto is defined %}

На одном ZT-706S с OpenOSC {{ board.observed.on_firmware }}, когда в строке Run mode стояло {{ says(board.observed.interleave_auto.run_mode) }}, а канал 1 работал один при 10 нс на деление, строка показывала {{ says(board.observed.interleave_auto.row) }}.
{% endif %}

{{ photo("instrument-performance-auto-active", "Страница Performance, 1 из 2, на одном ZT-706S с OpenOSC " ~ board.observed.on_firmware ~ ": снимок, сохранённый самим прибором. В строке Interleave CH1 стоит " ~ board.observed.interleave_auto.row ~ ", в строке Run mode — " ~ board.observed.interleave_auto.run_mode ~ ".") }}
{% else %}
чередование работает и смещение для текущего режима измерено. `On, active uncal.` означает, что чередование работает, но смещение ещё не измерено. Если какое-то условие не выполнено, строка показывает `On, waits:` и называет его, например `On, waits: CH2 on`. В режиме Auto точно так же: `Auto, active` или `Auto, waits:`.
{% endif %}

{% if board.id == "zt703s" %}На этой модели чередование добавлено в OpenOSC. Заводская прошивка его не использует, поэтому считайте его экспериментальным. Пока смещение не измерено, два преобразователя могут давать на осциллограмме мелкую «гребёнку». Измерить смещение можно в строке {{ menu("Device", "Scope calibration", "Interleave offset") }}.
{% else %}На этой модели смещение между преобразователями можно измерить или задать вручную в строке {{ menu("Device", "Scope calibration", "Interleave offset") }}.
{% endif +%}

**Что может пойти не так.**

- В строке `On, waits: CH2 on`: выключите канал 2 на осциллографе.
- В строке `waits:`: слова после двоеточия называют первое невыполненное условие. Исправьте его и посмотрите на строку ещё раз.
- В режиме Auto прибор ждёт, пока включён Roll. Если чередование нужно в Roll, выберите On.
