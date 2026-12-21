{#! sources: wiki:Supported-Devices; zoyi:Overview (ZT-703S manual, PDF p. 5); boards/zt703s.yml; boards/zt706s.yml; src:include/openosc/board/capabilities.hpp; src:src/ui/settings/properties.cpp; wiki:Mod-ESP32-C3-Wireless-Module; release:v0.23.19; release:v0.23.20 !#}
OpenOSC работает на двух приборах — ZT-703S и ZT-706S. У них общие экран, клавиши, память и большая часть
аппаратной платформы, но различаются детали, перечисленные в таблице ниже. Если у вас есть руководство или видео
по другой модели, таблица подскажет, что относится именно к вашему прибору.

| | ZT-703S | ZT-706S |
| --- | --- | --- |
| Статус тестирования | Основное устройство разработки и тестирования OpenOSC. | Работает на приборах пользователей. Многие функции на этой модели не проверены. |
| Осциллограф | 2 канала. Чередование (Interleave) CH1: Off, On или Auto. Документация OpenOSC называет его экспериментальным для этой модели. | 2 канала. Чередование CH1: Off, On или Auto. |
| Шкала мультиметра | 25 000 отсчётов | 66 000 отсчётов |
| Генератор сигналов | Встроенный ЦАП (DAC). Меандр также формируется через ШИМ. | Внешний модуль генератора, до 10 МГц для синуса. |
| Уровень генератора | Профили уровня ЦАП: Low, High и Custom codes | Амплитуда в вольтах с шагом 0,1 В |
| Имена файлов | Содержат `ZT703S` | Содержат `ZT706S` |
| Опциональный беспроводной модуль | См. список чипов ниже | См. список чипов ниже |

В руководстве каждой модели опущены разделы, которые к ней не относятся. Если утверждение касается только одной
модели, она указывается явно.

**Статус тестирования {{ board.label }}.** {{ board.status }}

**Что проект сообщает о беспроводном модуле (Wireless Module)** по моделям и чипам:

- **ZT-706S с ESP32-C3:** в списке поддерживаемых устройств указано «проверена сборка, на железе не тестировалось».
  Вики-страница модуля утверждает, что он работает.
- **ZT-706S с ESP32-S3:** примечание к выпуску v0.23.19 и вики говорят, что он работает; тест на реальном приборе
  не упомянут.
- **ZT-703S с ESP32-C3:** в списке поддерживаемых устройств указано «протестировано на железе», и примечание к
  выпуску v{{ version }} подтверждает проверку.
- **ZT-703S с ESP32-S3:** примечание к выпуску v0.23.19 и вики говорят, что он работает; тест на железе не упомянут.

Сам модуль описан в разделе {{ ref("settings/wireless-module", "Беспроводной модуль") }}.

### Что проверял автор OpenOSC

В описании выпуска v{{ version }} автор пишет: «Проверено на ZT703S с ESP32-C3 и выполнены автономные проверки для
обеих моделей». Это собственная проверка проекта OpenOSC, отдельная от проверок авторов руководства.

{% if board.observed is defined %}
### Что мы наблюдали на одном экземпляре ZT-706S

Ниже приведены показания одного ZT-706S. Они не являются техническими характеристиками, а общий статус проверок
указан в уведомлении в начале книги.

| Что делали | Что получили |
| --- | --- |
| Генератор, синус, установка {{ board.observed.generator_sine.setting }}, замер вторым ZT-706S | {{ board.observed.generator_sine.peak_to_peak }} пик-пик, {{ board.observed.generator_sine.frequency }} |
| Опорный меандр на клемме генератора (выход выключен, щуп ×10, первый замер) | {{ board.observed.probe_reference.peak_to_peak }}, {{ board.observed.probe_reference.frequency }} |
| Опорный меандр, щуп ×10, канал 10:1, 500 мкс/дел (второй замер) | {{ board.observed.probe_reference.readout_peak_to_peak }} пик-пик, {{ board.observed.probe_reference.readout_frequency }}, RMS {{ board.observed.probe_reference.readout_rms }}, скважность {{ board.observed.probe_reference.readout_duty }} |
| Settings › Device › Performance, Interleave CH1 = Auto, 500 мкс/дел | run mode {{ says(board.observed.performance_page.run_mode) }}; Interleave CH1 {{ board.observed.performance_page.interleave_ch1 }}; record memory {{ says(board.observed.performance_page.record_memory) }} |
| Settings › Device › Scope calibration › Interleave offset | offset {{ says(board.observed.interleave_offset_page.offset) }}; in force {{ says(board.observed.interleave_offset_page.in_force) }}; saved {{ says(board.observed.interleave_offset_page.saved) }}; отказ: {{ says("Needs CH1 alone at 10/25 ns, no Roll/GEN") }} |
| Тот же раздел, запуск чуть позже на 10 нс/дел | before {{ says(board.observed.interleave_offset_measured.before) }}; offset {{ says(board.observed.interleave_offset_measured.offset) }}; in force {{ says(board.observed.interleave_offset_measured.in_force) }}; saved {{ says(board.observed.interleave_offset_measured.saved) }} |
{% endif %}

::: {.callout .tip}
Если какая-либо функция на вашем {{ board.label }} работает не так, как описано, разработчики OpenOSC будут рады
узнать об этом. Порядок первичной проверки и отправки отчёта приведён в разделе
{{ ref("troubleshooting/symptoms", "Симптомы и способы устранения") }}.
:::
