{#! fingerprint: 82639c7f25bdb64c !#}
{#! sources: wiki:Screenshots-and-Captures; wiki:Settings-Menu; src:src/application/settings/actions.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Удаляет все снимки экрана из `/openosc/SCREENSHOTS`. Прежде чем спросить, строка считает файлы. Запрос подтверждения {{ says("CLEAR SCREENSHOTS?") }} затем говорит, сколько их и где они, например 12 PNG/BMP screenshots в `/openosc/SCREENSHOTS`, и сначала в нём выбрана отмена (Cancel). Удаление начнётся, только если выбрать {{ says("Delete all screenshots") }}. Если снимков нет, строка сообщает {{ says("No screenshots") }} и ничего не спрашивает. Пока сохраняется снимок, строка не действует и появляется сообщение {{ says("Finish screenshot first") }}.

Как сначала сохранить снимки на компьютер, рассказано в разделе {{ ref("files/screenshots", "Копирование на компьютер") }}.
