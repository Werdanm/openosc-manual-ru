{#! fingerprint: 0872b52b04c8b521 !#}
{#! open: ZT-706S: the one picture of this page is a screenshot from one ZT-706S running OpenOSC 0.23.19. The emulator does not reach Settings, so no picture made on a computer exists. !#}

{#! sources: src:src/ui/settings/information.cpp; src:include/openosc/board/generated/zt703s.hpp; src:include/openosc/board/generated/zt706s.hpp; src:locales/en.json !#}
About показывает, какая прошивка работает на приборе. Менять здесь нечего. Первая строка — версия установленной OpenOSC. Вторая — модель и процессор, для которых собрана прошивка ({{ board.name }} / STM32H7B0): это текст из самой сборки, с микросхемы прибор его не считывает (в сборке для прибора, в котором заменили процессор, там названа GD32H737VMT6: {{ ref("mods/gd32", "Другой процессор: GD32H737") }}). Третья — библиотека дисплея и её версия. Сообщая о проблеме, приведите первые две строки; см. {{ ref("troubleshooting/symptoms", "Симптомы и способы устранения") }}.

{% if board.id == "zt706s" %}
{{ photo("instrument-about", "Страница About на одном ZT-706S с OpenOSC " ~ board.observed.on_firmware ~ ": снимок, сохранённый самим прибором, с путём Settings / Device / About, версией OpenOSC, моделью и библиотекой дисплея.") }}

На одном {{ board.label }} с OpenOSC {{ board.observed.on_firmware }} первая строка была OpenOSC {{ board.observed.on_firmware }}, вторая — {{ board.observed.about_board_line }}. В другой версии прошивки в первой строке будет её собственный номер.
{% endif +%}
