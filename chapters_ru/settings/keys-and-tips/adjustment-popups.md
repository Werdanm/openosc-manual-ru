{#! fingerprint: f7779053ed8c9230 !#}
{#! sources: src:src/ui/settings/properties.cpp; src:src/settings/preferences_json.cpp; src:src/application/instruments/scope_adjustments.cpp; src:src/application/instruments/scope_keys.cpp; src:src/application/instruments/editor_keys.cpp; src:src/application/instruments/scope_editor_keys.cpp; src:src/application/instruments/meter_keys.cpp; src:src/ui/application_view.cpp; release:v0.23.11; release:v0.23.16; locales/en.json !#}
Когда клавиша меняет настройку, поверх изображения ненадолго появляется сообщение с новым значением: не нужно искать его на карточках.

**Варианты.** {{ choices("settings/keys-and-tips/adjustment-popups") }}. По умолчанию — {{ default("settings/keys-and-tips/adjustment-popups") }}.

- {{ says("Off") }}: сообщений нет. При смене связи всё равно появляется короткое уведомление, например CH1 AC; его отключает строка {{ says("Completions") }}.
- {{ says("DMM") }}: на мультиметре сообщение показывает функцию после того, как измеритель её подтвердил.
- {{ says("Scope") }}: на осциллографе сообщение показывает новое значение после изменения вольт на деление, времени на деление, положения, сдвига, уровня, режима, фронта или связи запуска, курсора, предзапуска или масштаба математики.
- {{ says("Both") }}: {{ says("DMM") }} и {{ says("Scope") }} вместе.

Значение On, сохранённое в более старой версии прошивки, читается как {{ says("Both") }}.

**Когда менять.** Включите сообщения, пока осваиваете клавиши: новое значение будет видно прямо поверх изображения. Выберите {{ says("Off") }}, если изображение ничего не должно закрывать.

1. Удерживайте {{ key("MENU") }}, чтобы открыть Настройки.
2. Выберите {{ menu("Keys & tips", "Adjustment pop-ups") }} и нажмите {{ key("MENU") }}. Варианты откроются списком.
3. Клавишами {{ key("↑") }} и {{ key("↓") }} перейдите к нужному варианту.
4. Нажмите {{ key("MENU") }}, чтобы выбрать его.

Сообщение держится около секунды, а при смене экрана исчезает сразу. Чтобы вернуть всё как было, выберите {{ says("Off") }}.
