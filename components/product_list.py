from selenium.webdriver.support import expected_conditions as EC

from locators.shop_locators import ShopLocators
from pages.base_page import BasePage


class ProductList(BasePage):
    def scroll_to_end(self, max_swipes=20):
        products = self.wait.until(EC.presence_of_element_located(ShopLocators.PRODUCTS_SCREEN))
        bounds = products.rect
        for _ in range(max_swipes):
            can_scroll_further = self.driver.execute_script("mobile: scrollGesture", {
                "left": bounds["x"],
                "top": bounds["y"],
                "width": bounds["width"],
                "height": bounds["height"],
                "direction": "down",
                "percent": 0.8,
            })
            if not can_scroll_further:
                return
        raise AssertionError(f"Product list did not reach the end after {max_swipes} swipes")

    def last_product_is_visible(self):
        return self.wait.until(EC.visibility_of_element_located(ShopLocators.LAST_PRODUCT)).is_displayed()
