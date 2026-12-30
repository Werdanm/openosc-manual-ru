{#! fingerprint: 61f9c76dcff06e54 !#}
{#! sources: wiki:Screenshots-and-Captures; wiki:Settings-Menu; src:src/application/settings/actions.cpp; src:src/application/captures.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Удаляет все файлы осциллограмм из `/openosc/CAPTURES`. Прежде чем спросить, строка считает файлы. Запрос подтверждения {{ says("CLEAR WAVEFORMS?") }} затем говорит, сколько их и где они, например 4 CSV/RAW waveforms в `/openosc/CAPTURES`; другие файлы сохраняются. Сначала в нём выбрана отмена (Cancel). Если осциллограмм нет, строка сообщает {{ says("No waveforms") }} и ничего не спрашивает.

Пока идёт удаление, над клавишей {{ key("F4") }} вместо Back стоит {{ says("Stop") }}. Нажатие останавливает удаление, но уже удалённые осциллограммы не вернутся. Пока сохраняется осциллограмма, строка не действует.

Нужные осциллограммы сначала скопируйте на компьютер: {{ ref("files/captures", "Копирование осциллограммы на компьютер") }}. Их файлы описаны в разделе {{ ref("files/captures", "Сохранение осциллограмм") }}.
