## Мобильное тестирование (Android)

Инструменты: Appium 2 + UiAutomator2, Python, pytest, appium-pytest-kit, Page Object Model.

### Запуск локально

1. Запустить эмулятор Android и установить на него YuleCraft.
2. В отдельном терминале: `appium`
3. Из папки `mobile/`: `pytest tests/ -v`

### Что покрыто

- Фильтрация шаблонов (Cozy / Classic)
- Открытка с нуля (Start Blank), переключение Caption/Draw, Safe Guides
- E2E создание и сохранение открытки

### Артефакты

При падении автоматически сохраняются скриншоты, page source и логи Appium в `mobile/artifacts/`.

### CI

Workflow `.github/workflows/mobile-tests.yml` поднимает эмулятор, устанавливает APK и запускает тесты.

## CI и отчётность (Allure)

### Локальный запуск с Allure

1. Установить Allure CLI (Java 8+ и архив с `github.com/allure-framework/allure2/releases`, папку `bin` добавить в `PATH`).
2. Запустить тесты с сохранением результатов:
   - Мобильные (из `mobile/`): `pytest tests/ -v --alluredir=allure-results --reruns 2`
   - API (из корня): `pytest tests/manual -v --alluredir=allure-results --reruns 2 --cov=. --cov-report=html`
3. Открыть отчёт: `allure serve allure-results`

### Метрики

- **Покрытие** — `coverage.py` + `pytest-cov` (HTML-отчёт в `htmlcov/`).
- **Стабильность** — `pytest-rerunfailures` (`--reruns 2`); при наличии истории Allure помечает нестабильные тесты как `flaky`.
- **Дашборд** — Allure Report: Overview, Suites, Graphs (Stability distribution), Behaviors.

### CI (GitHub Actions)

- `.github/workflows/api-tests.yml` — API + contract-тесты, покрытие и Allure-отчёт.
- `.github/workflows/mobile-tests.yml` — Android-эмулятор, установка APK, мобильные тесты и Allure-отчёт.
- Артефакты (`allure-report`, `coverage-report`) доступны во вкладке Actions после каждого запуска.

