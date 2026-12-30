{#! fingerprint: 9b1b5bdd0f468ec6 !#}
{#! sources: wiki:Settings-Menu; src:src/application/settings/actions.cpp; src:include/openosc/storage/layout.hpp; src:locales/en.json !#}
Заново читает настройки из файла `/openosc/SETTINGS/settings.json` в памяти прибора. Нужна после того, как вы изменили этот файл на компьютере и скопировали обратно.

**Когда использовать.** Только после правки файла настроек на компьютере. Если для этого вставляется USB-кабель, сначала отсоедините от схемы все провода и щупы: {{ ref("safety/usb-not-isolated#before-cable", "Что делать") }}.

Изменения, сделанные на приборе и ещё не сохранённые, при этом теряются. Об этом сначала предупреждает вопрос, который задаёт строка: {{ says("Unsaved changes are replaced by the file") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Settings", "Files & USB", "Reload settings JSON") }} и нажмите {{ key("MENU") }}.
3. Экран спросит {{ says("RELOAD SETTINGS JSON?") }}, выбрана {{ says("Cancel") }}. Нажмите {{ key("↓") }}, чтобы выбрать {{ says("Reload") }}, затем {{ key("MENU") }}.

Если файл не читается, прибор оставляет текущие настройки и показывает сообщение об ошибке. Если файл повреждён, прибор откладывает его в сторону и восстанавливает резервную копию: {{ says("Bad settings archived; backup copy restored") }}.
