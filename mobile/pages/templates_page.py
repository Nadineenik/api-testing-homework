from pages.base_page import BasePage
from pages.card_editor_page import CardEditorPage


class TemplatesPage(BasePage):
    def assert_opened(self):
        self.matchers.assert_visible("Choose a Template")

    def select_filter(self, name: str):
        self.tap_text(name)

    def assert_template_visible(self, name: str):
        self.matchers.assert_visible(name)

    def assert_template_not_visible(self, name: str):
        self.matchers.assert_not_visible(name)

    def open_template(self, name: str):
        self.tap_text(name)
        return CardEditorPage(self.driver)
    