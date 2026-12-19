import pytest


@pytest.mark.blank
def test_start_blank_and_toggle_modes(home_page):
    editor = home_page.start_blank()
    editor.assert_opened()
    editor.matchers.assert_visible("Blank Card Studio")

    editor.switch_blank_mode("Caption")
    editor.switch_blank_mode("Draw")

    preview = editor.open_preview()
    preview.assert_opened()
    preview.toggle_safe_guides()
    