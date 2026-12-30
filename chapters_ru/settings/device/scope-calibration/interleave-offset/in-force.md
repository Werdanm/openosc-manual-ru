{#! fingerprint: a834164e9311701d !#}
{#! sources: src:src/ui/settings/calibration_rows.cpp; src:src/application/zero_calibration.cpp; src:src/instrument/zero_calibration.cpp; wiki:Calibration !#}
Строка только для чтения. Она показывает смещение чередования, которое сейчас применяется к новым захватам канала 1. Оно может отличаться от сохранённого: предварительное значение действует, пока вы его не сохраните, не отмените или не перезапустите прибор.

Значение указано в кодах АЦП, например `-0.3 codes`. Что такое смещение, объяснено в строке {{ menu("Device", "Scope calibration", "Interleave offset", "Offset") }}.

**Что делать.** Ничего. Сравните эту строку с {{ menu("Device", "Scope calibration", "Interleave offset", "Saved") }}. Если в обеих стоят числа и они различаются, действует предварительное значение. Выберите Save, чтобы сохранить его, или Cancel, чтобы вернуться к сохранённому. Если в Saved стоит {{ says("Factory") }}, строки выглядят по-разному и без предварительного значения: своего ничего не сохранено, а In force показывает встроенное значение числом{% if board.observed is defined and board.observed.interleave_offset_measured is defined %}, на нашем приборе `{{ board.observed.interleave_offset_measured.before }}`{% endif %}. Если вы не уверены, вводили ли своё, выберите Cancel: снова будет действовать встроенное значение.
