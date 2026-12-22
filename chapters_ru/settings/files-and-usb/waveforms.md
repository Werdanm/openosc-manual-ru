{#! fingerprint: c8d4266df7cd3304 !#}
{#! sources: wiki:Screenshots-and-Captures; wiki:Settings-Menu; src:src/application/captures.cpp; src:src/application/controller.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Показывает список осциллограмм, сохранённых в `/openosc/CAPTURES`, с именами и размерами. Имена начинаются с `CAP` и номера и заканчиваются на `.CSV` или `.RAW`, у сжатых файлов добавлено `.GZ`.

{{ key("F3") }} удаляет выбранную осциллограмму после подтверждения {{ says("DELETE THIS WAVEFORM?") }}; сначала в нём выбрана отмена (Cancel). Пока сохраняется осциллограмма, удаление невозможно: появляется сообщение {{ says("Finish waveform save first") }}.

Как сохранять осциллограммы и какие файлы при этом получаются, рассказано в разделе {{ ref("files/captures", "Сохранение осциллограмм") }}.
