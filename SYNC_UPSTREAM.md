# Синхронизация русского форка с `exabit-io/openosc-manual`

Все переводы и локализованные ресурсы вынесены в отдельные папки и файлы, чтобы при обновлении из оригинального репозитория не было конфликтов в главах, шаблонах и описаниях прибора.

## Структура форка

### Только русская версия (не конфликтует с апстримом)
- `chapters_ru/` — **112** переведённых `.md`-файлов (главы `1–14`, `30–36` для ZT-703S). Непереведённые файлы (например, 76 автогенерируемых подстраниц `settings/*/*`) автоматически подтягиваются из `chapters/`.
- `templates_ru/` — русские `cover.html`, `notice.html`, `page.html` (с откатом на `templates/`).
- `shots.ru.yml` — русские подписи `alt:` поверх оригинального `shots.yml` (скриншоты остаются английскими).
- `boards_ru/zt703s.yml` — только русские поля `status` и `manual_tested` поверх `boards/zt703s.yml` (характеристики, кнопки и маркировки берутся из апстрима).
- `manual.ru.yml` — оглавление русской сборки (`1–14`, `30–36`), ссылающееся на все оверлеи выше.
- `locales/{ru,en}.json` и `tools/i18n_ru.py` — двуязычный словарь UI OpenOSC (`Русское меню (English)`).

### Минимальный патч поверх апстрима (проверять при `git merge`)
- `tools/build.py` — флаги `--manifest`, `--chapters`, `--templates`, поддержка оверлеев с откатом на оригиналы, `lang: ru`, двуязычные `menu()`/`says()` и явная нумерация глав (`number:`).
- `tools/shots.py` — опциональный параметр `override_path` в `load_board()` и `load_catalog()`.
- `tools/check.py` — флаг `--chapters` (с откатом для проверки `ref("...#place")` в `chapters/`).
- `.github/workflows/{build,site,publish}.yml` — сборка только `zt703s` с `--manifest manual.ru.yml` и `--chapters chapters_ru`.

## Одноразовое восстановление оригиналов из апстрима

После подключения удалённого репозитория `upstream` верните нетронутые английские оригиналы на место, чтобы в будущем `git merge upstream/main` проходил без конфликтов:

```bash
git remote add upstream https://github.com/exabit-io/openosc-manual.git
git fetch upstream
git checkout upstream/main -- chapters templates shots.yml boards/zt703s.yml
git commit -m "Restore unmodified upstream English sources alongside *_ru overlays"
```

## Обновление при выходе новой версии оригинала

```bash
git fetch upstream
git merge upstream/main
```

После слияния посмотрите, какие из переведённых вами глав изменились в оригинале:

```bash
git diff --name-only ORIG_HEAD HEAD -- chapters/
```

Обновите только нужные файлы в `chapters_ru/` (при необходимости также проверьте новые строки в `shots.yml`, `templates/` и `boards/zt703s.yml` и перенесите переводы в `shots.ru.yml`, `templates_ru/`, `boards_ru/zt703s.yml`).

Новые секции, которые появились в `chapters/`, но ещё не переведены в `chapters_ru/`, **не ломают сборку**: `tools/build.py` автоматически подставит английский оригинал из `chapters/`, пока вы не добавите перевод.
