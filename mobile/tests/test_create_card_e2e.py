import pytest


@pytest.mark.e2e
@pytest.mark.xfail(reason="Known bug: Save Card doesn't persist to My Cards yet", strict=False)
def test_create_and_save_card(home_page):
    templates = home_page.create_card()
    templates.assert_opened()

    editor = templates.open_template("Classic Christmas")
    editor.assert_opened()
    editor.apply_chip("С Новым годом!")

    preview = editor.open_preview()
    preview.assert_opened()
    preview.save_card()
    preview.assert_saved_banner()

    my_cards = home_page.open_my_cards()
    my_cards.assert_opened()
    my_cards.matchers.assert_not_visible("Empty View")
