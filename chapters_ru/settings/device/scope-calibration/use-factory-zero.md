{#! fingerprint: b7f7ec1d477f4d9d !#}
{#! sources: src:src/application/settings/actions.cpp; src:src/application/zero_calibration.cpp; src:src/calibration/zero_selection.cpp; src:locales/en.json; wiki:Calibration !#}
Отключает обе поправки нуля: аппаратную и программную. Для новых захватов осциллограф возвращается к заводскому нулю. Пригодится, если калибровка нуля только ухудшила показания.

**Что меняется.** Обе поправки нуля отключаются. Измеренные значения остаются в файлах калибровки, так что ничего не теряется. Новая калибровка аппаратного или программного нуля снова включит свою поправку. Поправки усиления не затрагиваются: они в строке {{ menu("Device", "Scope calibration", "Gain") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Device", "Scope calibration", "Use factory zero") }} (страница {{ row_page("settings/device/scope-calibration/use-factory-zero") }} списка {{ menu("Scope calibration") }}) и нажмите {{ key("MENU") }}.
3. Экран спросит {{ says("USE FACTORY ZERO?") }} и покажет {{ says("Disable hardware + software") }} и {{ says("Saved zero values are kept") }}. Сначала выбрана отмена, {{ says("Cancel") }}. Нажмите {{ key("↓") }}, чтобы выбрать действие, затем {{ key("MENU") }}.
4. Прочитайте сообщение. Если всё получилось, это {{ says("Factory zero applies to new captures") }}.

**Что может пойти не так.** Если аппаратный ноль отключить не удалось, программный всё равно отключается: {{ says("Software zero off; hardware zero kept") }}. Выполните действие ещё раз. Если файл нуля ещё не прочитан, появляется {{ says("Zero JSON unread: Reload zero JSON first") }}. Тогда сначала выберите {{ menu("Device", "Scope calibration", "Reload calibration JSON") }} и попробуйте снова.
