from appium.webdriver.common.appiumby import AppiumBy


class ReviewModalLocators:
    MODAL = (AppiumBy.ACCESSIBILITY_ID, "review modal")
    MESSAGE = (AppiumBy.XPATH,
               '//*[starts-with(@text, "Thank you for submitt")]')
    CONFIRM = (AppiumBy.XPATH,
               '//*[@text="OK" or @text="Ok" or @text="Close Modal"]')
