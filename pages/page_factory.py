from components.header import Header
from components.product_list import ProductList
from components.review_modal import ReviewModal
from pages.shop_page import ShopPage


class PageFactory:
    def __init__(self, driver):
        self.driver = driver

    def header(self):
        return Header(self.driver)

    def shop(self):
        return ShopPage(self.driver)

    def product_list(self):
        return ProductList(self.driver)

    def review_modal(self):
        return ReviewModal(self.driver)
