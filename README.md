# UI-tests Android

Python, pytest, Appium and Page Object

## Start-up

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Start

Start appium server:

```bash
python -m pytest -v
```

## Structure

## Header tests

`components.header.Header` models the catalog header; `PageFactory` creates page objects for the current driver. `tests/test_header.py` checks the four visible header controls, opening the menu and returning to the catalog, and the four sort choices. The selectors use accessibility IDs observed in Appium Inspector.

Run from the catalog screen with an Appium server and Android device available:

```bash
python -m pytest tests/test_header.py -v
```

Reusable UI components live in `components/`; element selectors live in `locators/`, grouped by component or screen. Pages and components use these selectors, while `PageFactory` creates them with the same driver.

## Docker

The Docker image contains Python and the test suite. An Android device or emulator and an Appium server with the UiAutomator2 driver are still required outside the container. Install `com.saucelabs.mydemoapp.rn` on that device before running the tests.

Start Appium on the host with an address accessible to Docker:

```bash
appium --address 0.0.0.0 --port 4723
```

Then run the tests:

```bash
docker compose run --build --rm tests
```

By default, Docker connects to `http://host.docker.internal:4723`. Set `APPIUM_URL` for another server. `APPIUM_APP_PACKAGE`, `APPIUM_APP_ACTIVITY`, `APPIUM_DEVICE_NAME`, and `APPIUM_UDID` can also be supplied as environment variables. Set `APPIUM_UDID` when multiple Android devices are connected to the Appium host.

After every test, Appium terminates the app and clears its local data. The next test starts with default local state, and the final test leaves its data cleared. This also removes saved logins and local settings; backend account data requires separate cleanup.

## Geo Location tests

`tests/test_geo_location.py` checks navigation from the menu and compares the latitude and longitude displayed by the app with the device's current coordinates read through Appium. Run with `python3 -m pytest tests/test_geo_location.py -v`. The coordinate test needs location services enabled and location permission granted to the app. It waits for a nonzero device location and allows a small difference while the position changes. This screen reads Android location services directly; it does not fetch coordinates from the app backend.
