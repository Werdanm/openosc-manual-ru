{#! fingerprint: cd5b644af4b1f058 !#}
{#! sources: wiki:Settings-Menu; README.md (OpenOSC firmware, Step 2 and localized files); src:src/ui/settings/properties.cpp; src:src/application/settings_actions.cpp; src:src/application/controller.cpp; src:scripts/i18n.py; src:locales/languages.json; src:locales/en.json; docs/TRANSLATING.md; release:v0.23.8; release:v0.23.10 !#}
{% set others = languages | rejectattr("code", "equalto", "en") | list %}
Язык меню и сообщений. Доступные языки зависят от установленного файла прошивки. Стандартный файл содержит только английский. Локализованный файл прошивки содержит английский и один дополнительный язык: {% for language in others %}{{ language.english }}{% if loop.revindex > 2 %}, {% elif loop.revindex == 2 %} или {% endif %}{% endfor %}. В списке каждый язык назван на нём самом и по-английски, например {{ others[0].name }} / {{ others[0].english }}, и отображаются только языки из вашего файла прошивки.

**Когда менять.** Когда в файле прошивки есть язык, который вам удобнее английского. После выбора экраны сразу перерисовываются на новом языке.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Settings", "Language") }} на странице {{ row_page("settings/language") }} списка Settings и нажмите {{ key("MENU") }}. Откроется список языков.
3. Клавишами {{ key("↑") }} или {{ key("↓") }} выберите нужный язык.
4. Нажмите {{ key("MENU") }} для сохранения или {{ key("F4") }} для закрытия списка без изменений.

Локализованный файл прошивки содержит пакет шрифтов для своего языка, и {{ ref("install/recovery", "Recovery") }} устанавливает его. Если пакет шрифтов отсутствует, прибор остаётся на прежнем языке и пишет {{ says("Language fonts not found; install the firmware .OSC in Recovery") }}. Установите файл прошивки заново через Recovery, чтобы восстановить шрифты (см. {{ ref("install/updating", "Последующие обновления") }}). Перед копированием файла на накопитель сохраните свои файлы, как описано в {{ ref("install/empty-drive#save", "Сначала сохраните свои файлы") }}: если незаменимый файл не копируется, остановитесь.
