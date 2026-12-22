{#! fingerprint: 99ee1e993d12a97f !#}
{#! sources: wiki:Screenshots-and-Captures; wiki:Settings-Menu; src:src/application/settings/actions.cpp; src:src/application/captures.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Удаляет все файлы осциллограмм из `/openosc/CAPTURES`. Остальные файлы в этой папке сохраняются, о чём и говорит запрос подтверждения {{ says("CLEAR WAVEFORMS?") }}. Сначала в нём выбрана отмена (Cancel).

Пока идёт удаление, над клавишей {{ key("F4") }} вместо Back стоит {{ says("Stop") }}. Нажатие останавливает удаление, но уже удалённые осциллограммы не вернутся. Пока сохраняется осциллограмма, строка не действует.

Нужные осциллограммы сначала скопируйте на компьютер. Их файлы описаны в разделе {{ ref("files/captures", "Сохранение осциллограмм") }}.
