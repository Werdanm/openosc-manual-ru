{#! sources: src:src/esp32/README.md (the Wireless SWD programmer, "Recover an instrument that cannot start OpenOSC", the GPIO5, GPIO6 and GPIO7 paragraphs); src:src/esp32/main/main.cpp (the standalone start); src:src/esp32/main/swd/dap_limits.hpp (the one check on a command); wiki:Installation (the boot block and "this unit's own calibration"); wiki:Memory-and-Flash-Layout; wiki:Mod-ESP32-C3-Wireless-Module (Development Mode; the rule to keep a wired programmer disconnected); board:inside (parts[220]: the NRST print by the coil; traced: nothing joins that pad to the processor) !#}
{#! open: Using the wireless programmer: from the project's pages and the module's source; none of it was run on an instrument of ours. The README's recovery route reads the module's USB console while the wiki forbids a cable in that socket once the module is wired: the two are not reconciled. The sentence on the standalone start not checking the protection level is our reading of main.cpp; the README does not say it. !#}
{% if board.inside is defined %}
**Мы не запускали программатор и не впаивали модуль в разобранную плату.** Всё ниже взято из README и исходного кода модуля.
{% else %}
**Мы не вскрывали ZT-703S и не впаивали модуль.** Всё ниже взято из README и исходного кода модуля.
{% endif +%}

### Запуск

Понадобится то, чего нет в этом руководстве: сборка OpenOCD с поддержкой TCP-бэкенда CMSIS-DAP (обычная 0.12.0 слишком стара), а также два файла из репозитория проекта вашей версии — `src/esp32/zt703s-swd.cfg` (назван в честь ZT-703S, используется для обеих моделей) и `src/esp32/swd_probe.py`. Проверочная команда только для чтения по Wi-Fi:

```
OPENOSC_DAP_HOST=192.168.4.1 openocd -f zt703s-swd.cfg -c 'init; targets; shutdown'
```

Подставьте фактический IP-адрес прибора (192.168.4.1 — собственная сеть модуля). По окончании закройте сеанс и выберите {{ says("Power") }}, чтобы вернуть связь с прибором:

```
python src/esp32/swd_probe.py --wifi 192.168.4.1 --close
```

### Чем приходится рисковать

- **Собственная калибровка прибора.** Первые 128 КиБ памяти процессора (заводской блок) содержат заводской загрузчик и калибровку именно этого экземпляра; OpenOSC никогда туда не пишет. Модуль передаёт процессору любую команду OpenOCD без ограничения адресов. Ошибочная запись способна безвозвратно испортить калибровку — восстановить её сможет только резервная копия этого же прибора. Сделайте копию заранее ({{ ref("install/back-to-stock", "Необязательно: резервная копия заводского блока") }}).
- **Открытый порт.** Порт принимает подключения от любого компьютера в той же сети. Любой, кто подключится к сети модуля (особенно с паролем по умолчанию), сможет переписать память. Сначала смените пароль ({{ ref("mods/wireless-first", "Первый запуск модуля отдельно") }}) и работайте только в доверенной сети.
- **Проводной программатор.** Два устройства на одних и тех же выводах будут конфликтовать, поэтому проводной программатор должен быть отключён. Чтобы воспользоваться им, при извлечённом аккумуляторе отпаяйте провода TMS и TCK модуля. Закрепите плату в держателе, нагрейте пайку и уберите припой оловоотсосом или оплёткой. Затем снова прогрейте площадку и снимите провод пинцетом, после чего дайте ей остыть. Подключайте тактирование проводного программатора к TCK, данные к TMS и землю к GND.{% if board.inside is defined %} На стороне дисплея напечатана вторая группа площадок TCK, TMS, GND и 3V; мы не проверяли, соединены ли они с отверстиями — если да, правило то же самое.{% endif +%}

### Дополнительные провода модуля

Три провода необязательны. **GPIO6** к выводу сброса процессора NRST позволяет модулю выполнять аппаратный сброс (GPIO6 с открытым стоком: только притягивает линию к земле). С ним к команде OpenOCD добавляется `-c 'reset_config srst_only srst_nogate connect_assert_srst'`. На наших фото мы не нашли NRST процессора{% if board.inside is defined %}: единственная подпись NRST на плате стоит у катушки {{ (board.inside.parts | selectattr("id", "equalto", "220") | first).marking }}, и её дорожку никто не прозванивал{% endif %}. **GPIO5**, замкнутый на землю при сбросе модуля, запускает его сеть и Bluetooth без участия прибора (для восстановления прибора, который не запускает OpenOSC). По коду видно, что этот запуск не проверяет уровень защиты, но README этого не упоминает. Кроме того, данные выводятся в USB-консоль модуля, хотя вики запрещает подключать кабель к припаянному модулю — эти источники противоречат друг другу, и мы ничего из этого не проверяли. **GPIO7**, замкнутый на землю при сбросе, переводит сам модуль в режим восстановления для повторной прошивки.
