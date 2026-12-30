{#! fingerprint: 11070f442406109b !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/application/instruments/scope_keys.cpp; src:src/application/instruments/recorder.cpp; src:src/ui/settings/key_guide.cpp; src:src/ui/settings/properties.cpp; wiki:Settings-Menu; wiki:Controls !#}
Определяет, что делает удержание клавиши F1 на экране осциллограмм.

**Варианты.** Для всех четырёх клавиш с удержанием варианты одни и те же, их двенадцать. Четыре действуют сразу, ничего не спрашивая: {{ says("AC/DC / MATH") }} при выбранном канале, {{ says("Home view") }}, {{ says("Reset zoom & pan") }} и {{ says("Pretrigger + Level 50%") }}. Остальные открывают панель или страницу.

- {{ says("Probe / MATH") }}: открывает список щупов выбранного канала или панель MATH, когда выбран MATH.
- {{ says("AC/DC / MATH") }}: переключает выбранный канал между связью по входу AC и DC или открывает панель MATH, когда выбран MATH.
- {{ says("Home view") }}: обе нулевые линии встают по центру, а сдвиг и увеличение сбрасываются.
- {{ says("Reset zoom & pan") }}: увеличение и сдвиг сбрасываются, а нулевые линии каналов остаются на месте.
- {{ says("Pretrigger + Level 50%") }}: уровень запуска и предзапуск встают на 50 %.
- {{ says("Cursor settings") }}: страница настроек курсоров.
- {{ says("Measurements") }}: панель {{ says("Measurements") }}.
- {{ says("Acquisition") }}: панель {{ says("Acquisition") }} на строке времени на деление. Частота дискретизации там показана, но задать её в этой панели нельзя.
- {{ says("Record memory") }}: панель {{ says("Acquisition") }} на строке глубины записи.
- {{ says("Recorder") }}: открывает Регистратор, как {{ key("HOLD") }} и {{ key("MODE") }} вместе. Как им пользоваться, рассказано в разделе {{ ref("recorder/record", "Как сделать запись") }}.
- {{ says("Interleave CH1") }}: Settings, Device, Performance, на строке чередования.
- {{ says("Decoder") }}: открывает панель {{ says("DECODER") }}, как {{ menu("Analyze", "Protocol decoder") }}. Клавиша {{ key("F4") }} затем возвращает к осциллограмме. Как пользоваться декодером, рассказано в разделе {{ ref("scope-decode/what-decoding", "Зачем нужен декодер") }}.

По умолчанию выбрано {{ says("Probe / MATH") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Keys & tips", "Scope shortcuts", "F1 hold") }} (строка {{ says("Scope shortcuts") }} — на странице {{ row_page("settings/keys-and-tips/scope-shortcuts") }} списка {{ menu("Keys & tips") }}) и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

Чтобы воспользоваться действием, удерживайте {{ key("F1") }} на экране осциллографа.

Чтобы вернуть прежнее поведение, выберите {{ says("Probe / MATH") }}.
