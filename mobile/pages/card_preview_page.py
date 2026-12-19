from pages.base_page import BasePage


class CardPreviewPage(BasePage):
    def assert_opened(self):
        self.matchers.assert_visible("Card Preview")

    def save_card(self):
        self.tap_text("Save Card")

    def assert_saved_banner(self):
        self.matchers.assert_visible("Exported 1080×1440 PNG & saved to My Cards")

    def toggle_safe_guides(self):
        self.tap_text("Safe Guides")
        self.matchers.assert_visible("Hide Guides")
        