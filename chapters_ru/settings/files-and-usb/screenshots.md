{#! fingerprint: 4f084978d030a967 !#}
{#! sources: wiki:Screenshots-and-Captures; src:src/application/images.cpp; src:src/application/controller.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Открывает просмотр снимков экрана, сохранённых в памяти прибора. Снимок сохраняется в `/openosc/SCREENSHOTS`, если удерживать {{ key("HOLD") }} одну секунду. Это не работает в режиме USB Remote, на экранах калибровки и пока прибор ждёт ответа на вопрос.

При просмотре {{ key("F3") }} удаляет открытый снимок после подтверждения {{ says("DELETE THIS IMAGE?") }}, а {{ key("F2") }} переключает размер: по экрану или полный. В запросе подтверждения сначала выбрана отмена (Cancel).

Как делать, просматривать и копировать снимки, рассказано в разделе {{ ref("files/screenshots", "Скриншоты") }}.
