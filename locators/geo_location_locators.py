from appium.webdriver.common.appiumby import AppiumBy


class GeoLocationLocators:
    SCREEN = (AppiumBy.ACCESSIBILITY_ID, "geo location screen")
    TITLE = (AppiumBy.XPATH, '//android.widget.TextView[@text="Geo Location"]')
    DESCRIPTION = (AppiumBy.XPATH, '//android.widget.TextView[@text="Below you will find the latitude and longitude. This screen will automatically start with observing the location. You can manually disable/enable it by clicking on the buttons. It will automatically stop observing the location when you leave the screen."]')
    LATITUDE = (AppiumBy.ACCESSIBILITY_ID, "latitude data")
    LONGITUDE = (AppiumBy.ACCESSIBILITY_ID, "longitude data")
