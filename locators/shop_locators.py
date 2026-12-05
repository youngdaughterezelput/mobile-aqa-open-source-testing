from appium.webdriver.common.appiumby import AppiumBy


class ShopLocators:
    PRODUCTS_SCREEN = (AppiumBy.ACCESSIBILITY_ID, "products screen")
    LAST_PRODUCT = (AppiumBy.ANDROID_UIAUTOMATOR,
                    'new UiSelector().text("Test.allTheThings() T-Shirt")')
    FIRST_IMAGE = (AppiumBy.ANDROID_UIAUTOMATOR,
                   'new UiSelector().className("android.widget.ImageView").instance(4)')
    VIEW_GROUP = (AppiumBy.ANDROID_UIAUTOMATOR,
                  'new UiSelector().className("android.view.ViewGroup").instance(34)')
    SECOND_IMAGE = (AppiumBy.ANDROID_UIAUTOMATOR,
                    'new UiSelector().className("android.widget.ImageView").instance(5)')
    ADD_TO_CART = (AppiumBy.ANDROID_UIAUTOMATOR,
                   'new UiSelector().text("Add To Cart")')
    SECOND_REVIEW_STAR = (AppiumBy.XPATH,
                          '(//android.widget.TextView[@text="󰓏"])[2]')
