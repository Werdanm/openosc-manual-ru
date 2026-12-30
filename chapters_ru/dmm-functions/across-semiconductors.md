{#! sources: circuits/circuits.yml (led, rectifier, transistor-switch); circuits/parts.yml (led-red, d-signal, d-schottky, q-npn: typical values from data sheets at small currents); tools/circuits.py (led_facts: battery, forward; rectifier_facts: diode_drop, schottky_drop; switch_facts: base_emitter, collector_on, collector_off); board:inside (parts[ss34]; measured.ss34_diode_test, ss34_diode_test_leads, ss34_diode_test_reversed); this manual: dmm-functions/across, dmm-functions/dc-voltage (the three checks and the USB cable before the leads touch), dmm-first/resistor (no voltage left), practice/led, practice/rectifier, practice/transistor-switch, dmm-functions/continuity-diode; book: The Art of Electronics, third edition, the sections of the rectifier and transistor-switch circuits (read for the citation; nothing is copied) !#}
{#! open: The voltage across a diode or a transistor: no figure yet. Every figure is worked out from the practice data (typical values from data sheets at small currents), none was read on an instrument. The transistor's base-to-emitter and collector-to-emitter pairs were not tried with the meter. The part printed SS34 on our board was read once, with the diode test across it in the board and the cell out; it is called a diode and nothing more, and the text does not call it a Schottky diode (the project lead's ruling, until a maker's document for that print is cited). We have not read the voltage across it with the instrument running. !#}
{% set c = circuits["led"].facts %}
{% set r = circuits["rectifier"].facts %}
{% set t = circuits["transistor-switch"].facts %}
Способ из раздела {{ ref("dmm-functions/across", "Напряжение на одном элементе") }} точно так же
работает на диодах и транзисторах. Сначала с поднятыми щупами выберите режим DC V и проверьте его
три признака, как в шагах 2–4 раздела {{ ref("dmm-functions/dc-voltage", "Как измерять") }}.
Ограничения на подключение щупов и проводов приведены в конце раздела
{{ ref("dmm-functions/across", "Напряжение на одном элементе") }}.

### Диод

Диод пропускает ток в одном направлении. В работающей схеме измерьте постоянное напряжение на нём:
красный щуп на анод, чёрный — на катод. Для светодиода из схемы
{{ ref("practice/led", "Светодиод и его резистор") }} (с перемычкой, замыкающей контур) красный
ставится на ряд анода, а чёрный — на ряд катода ({{ ref("bench/breadboard", "У рядов здесь есть имена") }}).

- **Проводит.** На диоде устанавливается его прямое падение напряжения. Типичные справочные
  значения при малых токах из набора для практики: {{ c.forward }} для красного светодиода,
  {{ r.diode_drop }} для кремниевого диода 1N4148 и {{ r.schottky_drop }} для диода Шоттки 1N5817
  (последние два используются в схеме {{ ref("practice/rectifier", "Выпрямитель и сглаживающий конденсатор") }}).
  У диода Шоттки падение меньше, чем у обычного кремниевого, и у любого диода оно растёт с
  увеличением тока.
- **Не проводит.** Диод, поставленный задом наперёд, не пропускает ток. Когда остальной контур цел, прочим деталям тогда ничего не достаётся, и всё напряжение источника ложится на диод, пока не превышено его обратное напряжение. Если красный щуп стоит на аноде, такое показание будет со знаком минус. Всё напряжение без знака минус указывает на оборванный диод. Выше этого предела деталь может пробиться, и тогда показание уже не равно напряжению питания. Величину предела мы здесь не приводим — она есть в паспорте самой детали.
- **Около 0 В.** Либо напряжение вообще не доходит до диода, потому что источник разряжен или контур разорван в другом месте, либо диод замкнут накоротко: см. {{ ref("dmm-functions/across", "Обрыв детали и короткое замыкание") }}.

Проверку выполняют тестом диодов ({{ ref("dmm-functions/continuity-diode", "Прозвонка и проверка диодов") }}),
который применяется только при выключенном питании ({{ ref("practice/led", "Что означают числа") }}).
Поэтому сначала отсоедините сигнальный провод генератора, если он подключён к схеме: даже при выключенном выходе на нём может оставаться опорный сигнал 1 кГц. Затем отсоедините батарейку и по разделу {{ ref("dmm-first/resistor#no-voltage", "Убедитесь, что напряжения не осталось") }} проверьте оба вывода диода. Если эти два вывода соединены и другими частями схемы, выньте один вывод диода, иначе показание будет относиться и к ним. Лишь затем включайте тест диодов. Он покажет
прямое падение на малом измерительном токе прибора — значение должно быть близко к тому, что вы
видели в работающей схеме. После этого поднимите оба щупа, вернитесь в DC V и снова проверьте его
три признака.

{% if board.inside is defined %}
{% set m = board.inside.measured %}
{% set ss = board.inside.parts | selectattr("id", "equalto", "ss34") | first %}
**Диод на нашей плате.** На стороне батареи платы установлена деталь с маркировкой {{ ss.marking }},
{{ ss.where }}. Мы определили её как {{ ss.what }} тестом диодов прямо на плате при вынутом
аккумуляторе. При положении щупов {{ m.ss34_diode_test_leads }} показание составило
{{ m.ss34_diode_test }}, а в обратном направлении — {{ m.ss34_diode_test_reversed }}. Замер был
однократным. Тест диодов использует собственный малый ток прибора, поэтому {{ m.ss34_diode_test }} —
не то значение, которое будет на детали во время работы схемы. Оно заметно ниже, чем
{{ r.diode_drop }} у 1N4148. На включённом приборе напряжение на ней мы не измеряли.
{% endif +%}

### Транзистор

В ключевой схеме транзистор либо открыт, либо закрыт. Измерьте постоянное напряжение между базой и
эмиттером (красный щуп на базу) и между коллектором и эмиттером (красный щуп на коллектор). Для
NPN-транзистора 2N3904 из схемы {{ ref("practice/transistor-switch", "Транзистор в качестве ключа") }},
где эмиттер сидит на общем проводе:

| Состояние | База – эмиттер | Коллектор – эмиттер |
|:------|:------------|:------------|
| Открыт | около {{ t.base_emitter }} | около {{ t.collector_on }} |
| Закрыт | близко к 0 В | около {{ t.collector_off }} |

Это типичные значения из набора. Показание коллектор–эмиттер заметно выше {{ t.collector_on }} при
напряжении база–эмиттер около {{ t.base_emitter }} указывает на то, что транзистор открыт не полностью.
Если батарейка подключена, а провод генератора снят с точки GEN, базу ничто не раскачивает:
транзистор закрыт, и верна вторая строка таблицы. Мы не измеряли эти пары на реальном мультиметре;
уровни осциллографа в том разделе также рассчитаны по этим типичным данным.

**Читать дальше.** {{ book("rectifier") }}. {{ book("transistor-switch") }}.
