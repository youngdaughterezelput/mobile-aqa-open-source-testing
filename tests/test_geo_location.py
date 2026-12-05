import math

from selenium.webdriver.support.ui import WebDriverWait


def open_geo_location(pages):
    header = pages.header()
    header.open_menu()
    header.open_geo_location_from_menu()
    location = pages.geo_location()
    location.allow_location_if_requested()
    return location


def test_geo_location_page_opens(pages):
    assert open_geo_location(pages).is_open()


def test_geo_location_matches_device_coordinates(driver, pages):
    location = open_geo_location(pages)
    assert location.is_open()
    def coordinates_match(_):
        device = driver.execute_script("mobile: getGeolocation")
        expected = float(device["latitude"]), float(device["longitude"])
        if not valid_coordinates(expected):
            return False
        actual = location.coordinates()
        if not valid_coordinates(actual):
            return False
        if all(abs(displayed - measured) < 0.001 for displayed, measured in zip(actual, expected)):
            return actual, expected
        return False
    actual, expected = WebDriverWait(driver, 30).until(
        coordinates_match,
        message="No valid displayed coordinates matching the device location appeared",)
    assert valid_coordinates(actual)
    assert valid_coordinates(expected)


def valid_coordinates(coordinates):
    latitude, longitude = coordinates
    return (
        all(math.isfinite(value) for value in coordinates)
        and -90 <= latitude <= 90
        and -180 <= longitude <= 180
        and coordinates != (0.0, 0.0)
    )
