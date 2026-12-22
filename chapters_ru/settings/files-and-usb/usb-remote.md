{#! fingerprint: ada74ff1a31978d3 !#}
{#! sources: wiki:USB-and-Remote-Mode; src:src/application/settings/actions.cpp; src:src/application/controller.cpp; src:locales/en.json !#}
Позволяет компьютеру управлять прибором по USB командами SCPI — стандартного языка команд для измерительных приборов. Пока включён USB Remote, клавиши не действуют, кроме двух случаев: удержание {{ key("MENU") }} выключает этот режим, а удержание {{ key("POWER") }} по-прежнему выключает прибор. Удержание {{ key("MENU") }} только выключает Remote: чтобы открыть Настройки, отпустите клавишу и удерживайте её снова.

USB Remote не включается в трёх случаях, и сообщение называет причину:

- контроллер USB выключен ({{ says("Disabled") }}) — сообщение {{ says("Enable USB controller first") }};
- контроллер в режиме Auto, но компьютер не найден — сообщение {{ says("USB Auto: no computer found") }};
- ещё идёт другая операция — сообщение {{ says("Finish active operations first") }}.

Подключение и команды описаны в разделе {{ ref("computer/remote", "Удалённое управление") }}.
