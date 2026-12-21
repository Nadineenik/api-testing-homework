import pytest
import allure
import pytest

@allure.feature("Мобильное приложение YuleCraft")
@allure.story("Галерея шаблонов")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Фильтр 'Cozy' скрывает 'Classic Christmas'")
def test_templates_cozy_filter(home_page):
    templates = home_page.open_templates()
    templates.assert_opened()

    templates.select_filter("Cozy")
    templates.assert_template_visible("Cozy Christmas")
    templates.assert_template_visible("Cute Christmas")
    templates.assert_template_not_visible("Classic Christmas")
    