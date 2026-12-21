from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.interruptions import dismiss_system_dialogs
from utils.matchers import by_text_or_desc, Matchers


class BasePage:
    def __init__(self, driver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.matchers = Matchers(driver, timeout)

    def _before_action(self):
        dismiss_system_dialogs(self.driver)

    def tap_text(self, text: str):
        self._before_action()
        element = self.wait.until(
            EC.element_to_be_clickable(by_text_or_desc(text))
        )
        element.click()

    def is_visible(self, text: str) -> bool:
        elements = self.driver.find_elements(*by_text_or_desc(text))
        return any(el.is_displayed() for el in elements)

    def hide_keyboard(self):
        try:
            self.driver.hide_keyboard()
        except Exception:
            pass
        