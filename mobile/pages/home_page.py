from pages.base_page import BasePage


class HomePage(BasePage):
    def open_templates(self):
        self.tap_text("Templates")
        return TemplatesPage(self.driver)

    def open_my_cards(self):
        self.tap_text("My Cards")
        return MyCardsPage(self.driver)

    def create_card(self):
        self.tap_text("Create a Card")
        return TemplatesPage(self.driver)

    def start_blank(self):
        self.tap_text("Start Blank")
        return CardEditorPage(self.driver)


# Импорты внизу, чтобы избежать циклов
from pages.templates_page import TemplatesPage
from pages.my_cards_page import MyCardsPage
from pages.card_editor_page import CardEditorPage
