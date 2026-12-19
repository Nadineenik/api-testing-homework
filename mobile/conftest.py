import logging
import os
from pathlib import Path
import pytest

from pages.home_page import HomePage
from pages.my_cards_page import MyCardsPage

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)


@pytest.fixture
def artifacts_dir():
    path = Path("artifacts")
    path.mkdir(exist_ok=True)
    return path


@pytest.fixture
def home_page(driver):
    return HomePage(driver)


@pytest.fixture(autouse=True)
def capture_on_failure(driver, request, artifacts_dir):
    yield
    rep = getattr(request.node, "rep_call", None)
    if rep and rep.failed:
        safe_name = request.node.name.replace("/", "_")
        screenshot = artifacts_dir / "screenshots"
        screenshot.mkdir(parents=True, exist_ok=True)
        try:
            driver.save_screenshot(str(screenshot / f"{safe_name}.png"))
            log.error("Скриншот сохранён: %s", screenshot / f"{safe_name}.png")
        except Exception as exc:
            log.warning("Не удалось сохранить скриншот: %s", exc)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
    