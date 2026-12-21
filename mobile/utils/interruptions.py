import logging
from appium.webdriver.common.appiumby import AppiumBy

log = logging.getLogger(__name__)

PERMISSION_BUTTONS = [
    (AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_button"),
    (AppiumBy.ID, "com.android.packageinstaller:id/permission_allow_button"),
    (AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_foreground_only_button"),
]


def dismiss_system_dialogs(driver) -> bool:
    """Закрывает системные диалоги разрешений, если они появились."""
    handled = False
    for by, value in PERMISSION_BUTTONS:
        buttons = driver.find_elements(by, value)
        for btn in buttons:
            if btn.is_displayed():
                btn.click()
                handled = True
                log.info("Interruption handled: permission dialog dismissed")
    try:
        alert = driver.switch_to.alert
        alert.accept()
        handled = True
        log.info("Interruption handled: alert accepted")
    except Exception:
        pass
    return handled
