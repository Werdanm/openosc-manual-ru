{#! fingerprint: 00c4d6d1a4c550c6 !#}
{#! open: Whether the square still runs while HOLD freezes the picture is not checked on a board; the source keeps the scope active while it is held. !#}
{#! open: The sources do not say why a reader would switch the reference off. !#}
{#! open: ZT-703S: the generator terminals are reported but not checked on a ZT-703S. !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/generator/waveform.hpp; src:src/generator/output.cpp; src:src/generator/module_output.cpp; src:src/instrument/poll.cpp; src:include/openosc/instrument/data_access.hpp; src:include/openosc/settings/preferences.hpp; src:src/settings/preferences_json.cpp; docs/SCPI_DESKTOP.md; release:v0.23.5; locales/en.json !#}
Опорный сигнал 1 кГц — это меандр, который прибор сам выдаёт для проверки щупа. Эта строка включает и выключает его. Пока вы её не меняли, стоит {{ default("settings/device/power/generator-reference") }}.

**Зачем он нужен.** Когда вы работаете с осциллографом, а ваш собственный выход генератора выключен, прибор выдаёт с генератора меандр 1 кГц. По нему проверяют и подстраивают щуп, как описано в разделе {{ ref("scope-first/probe", "Щуп и переключатель x1 / x10") }}.

**Когда менять.** Оставьте включённым, если хотите проверять щуп, не настраивая генератор. Выключите, если прибор не должен выдавать этот меандр при выключенном выходе. Зачем это может понадобиться, в источниках не сказано, так что решать вам.

Варианты: {{ choices("settings/device/power/generator-reference") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Device", "Power", "1 kHz reference") }} (страница {{ row_page("settings/device/power/generator-reference") }} списка {{ menu("Power") }}; сама строка {{ menu("Power") }} — на странице {{ row_page("settings/device/power") }} списка {{ menu("Device") }}) и нажмите {{ key("MENU") }}. Значение переключится сразу.

Чтобы вернуть прежнее значение, нажмите {{ key("MENU") }} на этой строке ещё раз.

**Когда появляется меандр.** Только когда выполнены все условия:

- в строке стоит {{ says("On") }};
- вы работаете с осциллографом, а не с мультиметром;
- ваш выход генератора в состоянии {{ says("Off") }} (если его включить, опорный сигнал прекращается);
- выход генератора ничем не занят: прибор не выключается и не меняет тактовую частоту, не идёт калибровка нуля и не работает последовательный вывод мультиметра (см. {{ ref("dmm-tools/logging", "Запись в файл") }}).
{% if board.id == "zt703s" %}
- после сбоя выхода генератора меандра нет, пока вы сами не выключите выход.
{% endif %}

Важно, какой прибор работает, а не что видно на экране. Открытое поверх осциллографа меню меандр не останавливает. В параллельном режиме, который программа включает командой SYST:PAR ON, осциллограф считается работающим, даже когда на экране мультиметр. Меандр тогда может быть на выходе при открытом мультиметре, поэтому сначала отсоедините провод.

**Как он выглядит.** Меандр 1 кГц с коэффициентом заполнения 50 %.
{% if board.id == "zt703s" %}
На ZT-703S это сигнал логического уровня с выхода генератора — того же, откуда выходит и ваш сигнал. Его напряжение в источниках не указано, поэтому измерьте его каналом 1.
{% else %}
На ZT-706S меандр выходит с сигнального контакта {{ board.generator_terminals.signal }} под резиновой крышкой с надписями **{{ board.markings.generator }}** и USB. В исходном коде прошивки указана номинальная амплитуда 3,0 В.
{% endif %}

**Запоминание.** Прибор хранит выбор вместе с остальными настройками. Off остаётся и после выключения и включения прибора, а строка, которую не меняли, остаётся в положении On.
