from pages.base_page import BasePage
from pages.card_preview_page import CardPreviewPage


class CardEditorPage(BasePage):
    def assert_opened(self):
        self.matchers.assert_visible("Card Editor")

    def apply_chip(self, chip_text: str):
        self.tap_text(chip_text)

    def open_preview(self):
        self.tap_text("Preview Card")
        return CardPreviewPage(self.driver)

    def switch_blank_mode(self, mode: str):
        self.tap_text(mode)
        