{#! fingerprint: b74ee34173ca788c !#}
{#! sources: src:src/application/settings/actions.cpp; src:src/instrument/zero_calibration.cpp; src:src/calibration/interleave_match_file.cpp; src:locales/en.json; wiki:Calibration !#}
Заново читает файлы калибровки осциллографа. Нужна после правки такого файла на компьютере: прибор применит новые значения без перезапуска.

**Что происходит.** Прибор заново читает файлы нуля, ШИМ, усиления и смещения чередования и применяет их к новым захватам. Сами значения при этом не меняются.
{% if board.id == "zt703s" %}
Файл профиля усиления и синхронизации чередования читается только при запуске, поэтому после его изменения нужен перезапуск.
{% endif +%}

**Когда использовать.** Только после правки файла калибровки на компьютере. Выполненную калибровку эта строка не отменяет. Каждый вид калибровки отменяется по-своему: см. {{ ref("calibration/how#effect", "Как выполнить калибровку") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Device", "Scope calibration", "Reload calibration JSON") }} (страница {{ row_page("settings/device/scope-calibration/reload-calibration-json") }} списка {{ menu("Scope calibration") }}) и нажмите {{ key("MENU") }}.
3. Прочитайте сообщение на экране.

Если всё прошло хорошо, это {{ says("Calibration loaded for new captures") }}.

**Что может пойти не так.** {{ says("Cannot load calibration JSON") }} означает, что файл не удалось использовать. {{ says("Calibration JSON repaired") }} означает, что файл был повреждён: он отложен под новым именем, в котором есть `.bad`, и используется предыдущая версия, если она пригодна.
