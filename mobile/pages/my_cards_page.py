from pages.base_page import BasePage


class MyCardsPage(BasePage):
    def assert_opened(self):
        self.matchers.assert_visible("My Cards")
        