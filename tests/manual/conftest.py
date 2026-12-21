import pytest
import requests
from faker import Faker
import allure
import pytest

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

@pytest.fixture(autouse=True)
def attach_screenshot_on_failure(driver, request):
    yield
    rep = getattr(request.node, "rep_call", None)
    if rep and rep.failed:
        try:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception:
            pass

@pytest.fixture(scope="session")
def base_url():
    # Меняем на локальный сервер!
    return "http://127.0.0.1:8000"

fake = Faker()

@pytest.fixture
def api():
    session = requests.Session()
    # User-Agent больше не нужен, так как сервер локальный
    session.headers.update({"Content-Type": "application/json", "Accept": "application/json"})
    yield session
    session.close()

@pytest.fixture
def new_pet(api, base_url):
    pet_data = {
        "name": fake.first_name(),
        "status": "available",
        "photoUrls": ["https://example.com/photo.jpg"],
    }
    resp = api.post(f"{base_url}/pet", json=pet_data)
    assert resp.status_code == 200
    pet = resp.json()
    yield pet
    api.delete(f"{base_url}/pet/{pet['id']}")