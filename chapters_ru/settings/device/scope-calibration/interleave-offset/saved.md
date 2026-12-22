{#! fingerprint: 6aea243dc22579cc !#}
{#! sources: src:src/ui/settings/calibration_rows.cpp; src:src/application/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Строка только для чтения. Она показывает смещение чередования, записанное в файле калибровки. Если собственного смещения в файле нет, стоит {{ says("Factory") }}, и прибор использует встроенное значение.

**Что делать.** Ничего. Это значение прибор использует после перезапуска или после выбора Cancel. Чтобы сохранить действующее значение, выберите {{ menu("Device", "Scope calibration", "Interleave offset", "Save") }}. Чтобы убрать собственное смещение, выберите {{ menu("Device", "Scope calibration", "Interleave offset", "Reset to factory") }}.
