{#! sources: src:src/scpi/decode.cpp; src:src/scpi/decode_settings.cpp (Nodes[]; the numeric suffix, lines 118 and 119); src:src/scpi/engine.cpp (Engine::dispatch); src:include/openosc/decode/settings.hpp (the limits of the settings); src:include/openosc/decode/result.hpp and src:src/application/remote/backend.cpp (what the fields of the result are); docs/SCPI_DESKTOP.md; wiki:SCPI-Reference; the table: tools/scpi.py !#}
{#! open: Read from the firmware's source by tools/scpi.py on every build; none of these commands was run against an instrument of ours. The kind, choices and limits of each setting are the firmware's own table (Nodes[]); a limit it names by a constant is looked up in its headers. !#}
Это команды декодера протоколов: его переключатель, результат и настройки каждого протокола. Как пишется и сокращается имя, что такое запрос и установка и откуда берутся строки, сказано в разделе {{ ref("computer/remote-system", "Как читать таблицу") }}; как отправить команду — в разделе {{ ref("computer/remote", "Как подключается компьютер") }}. Число на конце имени можно писать сразу после короткой формы: `DEC:THR:CHAN1` вместо `DECode:THReshold:CHANnel1`. Ни одну из этих команд мы не проверяли на приборе.

Настройки берутся из таблицы в прошивке, поэтому каждая строка указывает тип значения, варианты или пределы, а в скобках — примечание прошивки о единицах записи в команде. Например, пределы `DECode:THReshold:CHANnel1` заданы в милливольтах, а примечание требует вольты по SCPI, поэтому диапазон составляет от −400 В до 400 В. Это то, насколько далеко идёт само число; оно ничего не говорит о том, что выдерживают щуп или вход: об этом — в разделе {{ ref("safety/limits", "Что выдерживают входы") }}. На канале, которому задан ток ({{ ref("scope-measure/current-probe", "Ток на осциллографе с помощью клещей") }}), уровень задаётся в амперах. Если две линии, которые читаются вместе, например два провода шины, стоят на каналах разных типов, статус декодера в `DEC:RES?` — `probe_types`.

::: {.callout .safety}
**Пара проводов: куда ставить щупы.** `DEC:CAN:SOUR DIFF` и `DEC:RS485:SOUR DIFF` читают разность CH1 минус CH2. **Острия** двух щупов ставят на два провода: для CAN — CH1 на CANH и CH2 на CANL; для RS-485 — CH1 на Data+ и CH2 на Data−. **Оба зажима земли** цепляют на общую точку шины, её земляной провод, и никогда — на провод пары: зажим замкнул бы этот провод на землю прибора, а через USB-кабель — и на землю компьютера. С подключённым кабелем сначала пройдите порядок из раздела {{ ref("safety/usb-not-isolated#what-to-do", "Что делать") }}. Сами шаги — в разделе {{ ref("scope-decode/others#pair", "Подключение к паре RS-485") }}.
:::

{{ scpi_table("decoder") }}

Ошибки, названные в строках, объяснены под таблицей в разделе {{ ref("computer/remote-system", "Статус, система, настройки, файлы и меню") }}.

### Ответ на `DEC:RES?`

Это одна строка из восемнадцати полей в таком порядке:
`status,protocol,events,lost,dropped,overflows,clipped,processed,samples,generation,sequence,timestampUs,origin,fingerprint,settingsHash,fsNumerator,fsDenominator,revision`.

- `status`: `done`, когда запись декодирована, иначе — этап или причина: `idle`, `decoding`, `cancelled`, `no_scale`, `out_of_range`, `channel_off`, `unsupported`, `timing`, `ac_coupled` или `probe_types`.
- `events` — события, вошедшие в результат. Для событий `lost` и кусков данных `dropped` не нашлось места, а `overflows` — это пачки, не поместившиеся в окно декодера. `clipped` считает точки, где вход пары проводов был на краю своего диапазона.
- Прочитано `processed` точек из `samples`. `fsNumerator`, делённое на `fsDenominator`, — частота дискретизации.
- Поля от `generation` до `fingerprint` называют запись. `WAV:KEY?` даёт те же пять для осциллограммы, которую вы читаете, с `samples` перед последним.
- `settingsHash` меняется вместе с настройками, `revision` — с каждым результатом, который появляется или стирается. `fingerprint` и `settingsHash` записаны в шестнадцатеричном виде, например `0x0012ABCD`.

Пока результата нет, `DEC:RES?` отвечает `NAN` с ошибкой -230. Порядок и имена взяты из исходного кода прошивки.
