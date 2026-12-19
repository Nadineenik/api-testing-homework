from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def by_text_or_desc(value: str) -> tuple[str, str]:
    """Универсальный XPath для Compose: ищем по text или content-desc."""
    return (
        AppiumBy.XPATH,
        f'//*[@text="{value}" or @content-desc="{value}"]',
    )


class Matchers:
    """Набор wait-safe проверок, чтобы тесты не использовали голые assert."""

    def __init__(self, driver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def assert_visible(self, value: str, message: str = ""):
        self.wait.until(
            EC.visibility_of_element_located(by_text_or_desc(value))
        )
        return True

    def assert_not_visible(self, value: str):
        elements = self.driver.find_elements(*by_text_or_desc(value))
        visible = [el for el in elements if el.is_displayed()]
        assert visible == [], f"Элемент '{value}' не должен быть виден"
        return True

    def assert_text_equals(self, actual: str, expected: str):
        assert actual == expected, f"Ожидали '{expected}', получили '{actual}'"
        return True

    def assert_any_visible(self, values: list[str]):
        for value in values:
            if self.driver.find_elements(*by_text_or_desc(value)):
                return True
        raise AssertionError(f"Ни один из элементов не найден: {values}")
    