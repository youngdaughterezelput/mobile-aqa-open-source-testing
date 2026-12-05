from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.geo_location_locators import GeoLocationLocators
from pages.base_page import BasePage


class GeoLocation(BasePage):
    def allow_location_if_requested(self):
        try:
            WebDriverWait(self.driver, 2).until(EC.alert_is_present()).accept()
        except TimeoutException:
            pass
    def is_open(self):
        return all(
            self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()
            for locator in (GeoLocationLocators.TITLE, GeoLocationLocators.DESCRIPTION))

    def coordinates(self):
        latitude = float(self.wait.until(EC.visibility_of_element_located(GeoLocationLocators.LATITUDE)).text)
        longitude = float(self.wait.until(EC.visibility_of_element_located(GeoLocationLocators.LONGITUDE)).text)
        return latitude, longitude
