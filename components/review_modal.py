from selenium.webdriver.support import expected_conditions as EC

from locators.review_modal_locators import ReviewModalLocators
from pages.base_page import BasePage


class ReviewModal(BasePage):
    def is_visible(self):
        return self.wait.until(EC.visibility_of_element_located(ReviewModalLocators.MODAL)).is_displayed()

    def message_is_visible(self):
        return self.wait.until(EC.visibility_of_element_located(ReviewModalLocators.MESSAGE)).is_displayed()

    def confirm_button_is_visible(self):
        return self.wait.until(EC.visibility_of_element_located(ReviewModalLocators.CONFIRM)).is_displayed()

    def confirm(self):
        self.click(ReviewModalLocators.CONFIRM)

    def is_closed(self):
        return self.wait.until(EC.invisibility_of_element_located(ReviewModalLocators.MODAL))
