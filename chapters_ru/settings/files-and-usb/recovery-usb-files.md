{#! fingerprint: ac7df2d045ab98ef !#}
{#! sources: wiki:Recovery; wiki:Settings-Menu; src:src/application/settings/recovery.cpp; src:src/application/settings/actions.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Перезапускает прибор в {{ ref("install/recovery", "Recovery") }}. В этом режиме память прибора видна на компьютере как USB-накопитель: можно копировать файлы в обе стороны и установить файл прошивки. Шаги установки — в разделе {{ ref("install/updating", "Обновление прошивки") }}, пункты меню Recovery — в разделе {{ ref("troubleshooting/recovery-screens", "Экраны Recovery") }}.

**Прежде чем выбрать эту строку**, отсоедините от схемы все провода и щупы, сигнальный провод генератора — первым. Прибор перезапускается, а кабель соединяет землю прибора с землёй компьютера: {{ ref("safety/usb-not-isolated#before-cable", "Что делать") }}.

Recovery может и записывать в память прибора: устанавливать прошивку, делать резервную копию, исправлять и форматировать накопитель. Прежде чем делать что-либо из этого, {{ ref("install/empty-drive#save", "сохраните свои файлы") }}.

В запросе подтверждения {{ says("OPEN RECOVERY?") }} сначала выбрана отмена (Cancel), {{ key("F4") }} тоже отменяет. Перед входом в Recovery прибор сохраняет настройки.
