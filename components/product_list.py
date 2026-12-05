from selenium.webdriver.support import expected_conditions as EC

from locators.shop_locators import ShopLocators
from pages.base_page import BasePage


class ProductList(BasePage):
    def scroll_to_end(self, max_swipes=20):
        products = self.wait.until(EC.presence_of_element_located(ShopLocators.PRODUCTS_SCREEN))
        bounds = products.rect
        for _ in range(max_swipes):
            if self.last_product_is_visible():
                return
            self.driver.execute_script("mobile: swipeGesture", {
                "left": bounds["x"],
                "top": bounds["y"],
                "width": bounds["width"],
                "height": bounds["height"],
                "direction": "up",
                "percent": 0.8,
            })
        assert self.last_product_is_visible(), (
            f"Last product did not appear after {max_swipes} swipes"
        )

    def last_product_is_visible(self):
        return any(element.is_displayed() for element in self.driver.find_elements(*ShopLocators.LAST_PRODUCT))
