{#! fingerprint: 605aa2721941738f !#}
{#! open: Settings, Plugins: we have not run a plugin on an instrument, and our emulator and screen test have no plugin engine. Described from src/application/instruments/plugins.cpp and src/ui/editors/plugin_properties.cpp. !#}
{#! sources: wiki:Plugins; src:src/ui/settings/catalog.cpp; src:src/application/settings/actions.cpp; src:src/application/instruments/plugins.cpp; src:src/ui/editors/plugin_properties.cpp; src:src/plugin/catalog.cpp !#}
Открывает панель **плагинов**: небольших программ (по одной на файл), которые кто-то написал, чтобы добавить прибору одну возможность.

**Когда это нужно.** Когда вы скопировали файл плагина на прибор и хотите запустить его, увидеть результат, изменить настройки или остановить.

1. Откройте {{ menu("Settings", "Plugins") }}. Это последняя строка перед {{ says("Back") }}.

Панель называется {{ says("Plugins") }}. Первая строка — {{ says("File") }}. Остальные строки появляются после выбора файла. При первом открытии панели создаётся папка для файлов, `/openosc/PLUGINS`. {{ key("F4") }} возвращает в «Настройки».

Раздел {{ ref("plugins/run", "Установка и запуск плагина") }} проведёт вас через всё это шаг за шагом.
