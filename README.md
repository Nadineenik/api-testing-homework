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

