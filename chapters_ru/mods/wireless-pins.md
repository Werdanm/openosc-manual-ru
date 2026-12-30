{#! sources: src:src/esp32/README.md (the wiring and link paragraphs, the Wireless SWD programmer, "Recover an instrument that cannot start OpenOSC"; "Ordinary companion functions use GPIO and support RDP1. The Wireless SWD menu item appears only on RDP0 development units."); src:src/application/companion/uart.cpp (Uart::open, Uart::close, debugAllowed); src:src/application/companion/menu.cpp (the panel's rows, built once); src:src/application/companion/link.cpp (the request that is refused); src:src/esp32/main/network.cpp (Development Mode is cleared when the level is not 0); src:src/esp32/main/main.cpp (the standalone start); src:include/openosc/companion/uart.hpp; src:include/openosc/companion/protocol.hpp (Baud, StopBits); the drawing: tools/wireless.py "link" with its cites; locales/en.json; wiki:Mod-ESP32-C3-Wireless-Module (Development Mode); wiki:Installation (the boot block and "this unit's own calibration"); wiki:Memory-and-Flash-Layout; board:inside (measured.wireless_swd_row) !#}
{#! open: What the module does with the two leads: from the firmware's source and the project's pages; none of it was run on an instrument of ours. Whether a retail ZT-706S is at readout protection level 0 is not stated by any source. The README's recovery route reads the module's USB console while the wiki forbids a cable in that socket once the module is wired: the two are not reconciled. The sentence on the standalone start not checking the protection level is our reading of main.cpp; the README does not say it. !#}
{% set m = board.inside.measured if board.inside is defined else none %}
{% if board.inside is defined %}
**Мы не впаивали модуль, поэтому всё ниже взято из исходного кода прошивки и страниц проекта.**
{% else %}
**Мы не вскрывали ZT-703S и не впаивали модуль.** Всё ниже взято из исходного кода прошивки и страниц проекта. Два вывода на ZT-703S и ZT-706S одинаковы.
{% endif +%}

Модуль использует два вывода процессора, PA13 и PA14, и попеременно выполняет по ним две разные задачи.

::: {.callout .jargon}
**Интерфейс программирования** процессора — пара встроенных линий SWD (serial wire debug). Программатор на этих линиях может остановить процессор, читать и писать его память (включая флеш с прошивкой) и снова запускать его. Линии называются SWDIO (данные) и SWCLK (тактирование). В вики площадки подписаны как TMS и TCK — это названия тех же линий в более старом интерфейсе JTAG.
:::

### Задача первая: канал связи

Любой модуль использует эти два провода как **последовательный канал**: биты идут друг за другом, по одному проводу в каждую сторону. Прибор передаёт по SWCLK (вывод PA14), который в простое имеет низкий уровень; высокий импульс на нём будит спящий модуль. Модуль передаёт по SWDIO (вывод PA13) и держит его в режиме входа до первого приветствия и во сне.

После каждого пробуждения связь стартует на 500 000 бод (8N2), затем стороны согласуют скорость до 4 000 000 бод и снижают её при потере ответов. У процессора нет аппаратного UART на этих двух выводах, поэтому прибор реализует канал программно через два таймера и DMA. Пока канал открыт, PA14 притянут к нулю, а PA13 настроен входом с подтяжкой вверх; при закрытии линии возвращаются в режим программирования (подтяжка вверх на PA13 и вниз на PA14). Через этот канал передаются удалённое управление, файловый менеджер, время и настройки.

{{ wireless("link", "Канал связи на выводах PA14 и PA13, нарисованный по исходному коду прошивки и README модуля. Показан только канал связи: программатор ниже использует те же две линии в другое время. Мы не впаивали модуль и не наблюдали это на приборе.") }}

### Задача вторая: беспроводной программатор

Модуль также умеет работать беспроводным программатором. Программа OpenOCD на компьютере может останавливать процессор, читать и писать память, ставить точки останова, сбрасывать чип и прошивать флеш. Для этого модуль использует протокол CMSIS-DAP по Wi-Fi (порт TCP 4441) или по Bluetooth LE через небольшую программу-мост. На время работы программатора линии забираются у канала связи, и удалённое управление с веб-страницей приостанавливаются.

::: {.callout .jargon}
**Защита от чтения (Readout Protection, RDP)** — настройка процессора, определяющая, что можно читать и менять в памяти снаружи. На уровне 0 (RDP0) ограничений нет; на более высоких уровнях (например, RDP1) доступ закрыт.
:::

Обычная связь работает на обоих уровнях. **Есть ли в вашем приборе программатор?** Только на уровне 0. И прибор, и сам модуль проверяют уровень защиты перед открытием порта. В коде прошивки панель строится один раз при первом открытии после старта. Если уровень не 0, в ней на одну строку меньше: последней, {{ says("Development") }}, которая открывает страницу с {{ says("Development Mode") }} и {{ says("Wireless SWD") }}. Откройте {{ menu("Settings", "Wireless Module") }} и проверьте. Наличие этой строки означает уровень 0; без неё модуль работает только как канал связи.

Две детали могут сбить с толку. Пока модуль выключен, страницы под {{ says("Wi-Fi options") }}, {{ says("Bluetooth") }}, {{ says("Time") }} и {{ says("Development") }} всё равно можно открыть, но, кроме {{ says("Power") }} и строк о времени, любая строка там — только текст: нажатие на неё ничего не делает. А нижнее сообщение {{ says("Disconnect SWD debugger before enabling") }} видно, пока модуль выключен и сообщить больше нечего. Это не проверка наличия отладчика.

{% if m is not none %}
{% if m.wireless_swd_row is not none %}
На нашем приборе строка {{ says("Wireless SWD") }} {{ "была" if m.wireless_swd_row else "не была" }} в меню. Ни один источник не сообщает, имеют ли розничные ZT-706S уровень RDP0.
{% else %}
Мы не проверяли это на нашем приборе, и ни один источник не сообщает, имеют ли розничные ZT-706S уровень RDP0.
{% endif %}
{% else %}
Ни один источник не сообщает, имеют ли розничные ZT-703S уровень RDP0.
{% endif +%}

### Режим разработки (Development Mode)

У прибора с RDP0 есть дополнительный параметр **Development Mode**. По умолчанию он выключен и хранится в модуле. Включить его можно строкой {{ says("Development Mode") }} в {{ menu("Settings", "Wireless Module") }}, {{ says("Development") }}, либо в разделе Services веб-страницы модуля (только пока прибор подтверждает уровень 0).

В этом режиме модуль запускает Wi-Fi сразу при подаче питания, подключается к сохранённой сети (или создаёт свою), отключает сон по простою, не засыпает при выключении прибора, если питание всё ещё есть, и игнорирует выключение строкой {{ says("Power") }} с сообщением {{ says("Development Mode keeps power on") }}. Веб-страница остаётся доступной даже во время перезагрузки прибора; после неё снова выберите {{ says("Power") }} для восстановления связи. Когда прибор находится в Recovery или канал разорван, программатор можно запустить прямо из веб-страницы (Services). Если прибор когда-либо сообщит уровень защиты отличный от 0, модуль сам сбросит эту настройку. Выключите её, чтобы вернуть ручное управление и сон.
