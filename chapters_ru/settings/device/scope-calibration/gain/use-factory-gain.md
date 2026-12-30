{#! fingerprint: 24fe6010b9e3465c !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/zero_calibration.cpp; src:src/instrument/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Отключает все сохранённые вами поправки усиления, на обоих каналах и всех пределах. Для новых захватов снова действуют заводские значения. Пригодится, если измерение усиления или согласование только ухудшило показания.

**Что меняется.** Измеренные значения остаются в `scope_gain.json`, так что ничего не теряется. Чтобы заменить поправку только одного предела, не пользуйтесь этой строкой: измерьте этот предел заново. Если сохранить новое измерение усиления, снова включатся все сохранённые значения, а не только новое. Поправки нуля не затрагиваются: для них есть {{ menu("Device", "Scope calibration", "Use factory zero") }}.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Device", "Scope calibration", "Gain", "Use factory gain") }} (страница {{ row_page("settings/device/scope-calibration/gain/use-factory-gain") }} своего списка) и нажмите {{ key("MENU") }}.
3. Экран спросит {{ says("USE FACTORY GAIN?") }} и покажет {{ says("Disable user gain") }} и {{ says("Saved gain values are kept") }}. Сначала выбрана отмена, {{ says("Cancel") }}. Нажмите {{ key("↓") }}, чтобы выбрать действие, затем {{ key("MENU") }}.
4. Прочитайте сообщение. Если всё получилось, это {{ says("Factory gain applies to new captures") }}.

**Что может пойти не так.** Если файл усиления не удаётся прочитать или сохранить, экран сообщает {{ says("Gain JSON unread or not saved; unchanged") }}, и ничего не меняется. Пока выбрано заводское усиление, согласование каналов отклоняется, чтобы не вернуть сохранённые значения: {{ says("Factory gain selected: saved cells would return") }}.
