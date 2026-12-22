{#! fingerprint: f6edd0126b7c1b72 !#}
{#! sources: wiki:Screenshots-and-Captures; wiki:Settings-Menu; src:src/application/settings/actions.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Удаляет все снимки экрана из `/openosc/SCREENSHOTS`. В запросе подтверждения {{ says("CLEAR SCREENSHOTS?") }} сначала выбрана отмена (Cancel); удаление начнётся, только если выбрать {{ says("Delete all screenshots") }}. Пока сохраняется снимок, строка не действует и появляется сообщение {{ says("Finish screenshot first") }}.

Как сначала сохранить снимки на компьютер, рассказано в разделе {{ ref("files/screenshots", "Скриншоты") }}.
