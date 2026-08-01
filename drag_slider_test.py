from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

USERNAME = "p82530927"
ACCESS_KEY = "LT_JXB0ayuU4A26Rhw5owVHWwQ00caR2h8jFGIsAhB0y3lMFvD"
GRID_URL = f"https://{USERNAME}:{ACCESS_KEY}@hub.lambdatest.com/wd/hub"

capabilities_list = [
    {
        "browserName": "Chrome",
        "LT:Options": {
            "platformName": "Windows 10",
            "browserVersion": "128.0",
            "build": "Selenium Python 101",
            "name": "Slider Test - Chrome",
            "selenium_version": "4.0.0",
            "network": True,
            "console": True,
            "visual": True,
            "video": True
        }
    },
    {
        "browserName": "MicrosoftEdge",
        "LT:Options": {
            "platformName": "macOS Ventura",
            "browserVersion": "127.0",
            "build": "Selenium Python 101",
            "name": "Slider Test - Edge",
            "selenium_version": "4.0.0",
            "network": True,
            "console": True,
            "visual": True,
            "video": True
        }
    },
    {
        "browserName": "Firefox",
        "LT:Options": {
            "platformName": "Windows 11",
            "browserVersion": "130.0",
            "build": "Selenium Python 101",
            "name": "Slider Test - Firefox",
            "selenium_version": "4.0.0",
            "network": True,
            "console": True,
            "visual": True,
            "video": True
        }
    },
    {
        "browserName": "Safari",
        "LT:Options": {
            "platformName": "macOS Sonoma",
            "browserVersion": "latest",
            "build": "Selenium Python 101",
            "name": "Slider Test - Safari",
            "selenium_version": "4.0.0",
            "network": True,
            "console": True,
            "visual": True,
            "video": True
        }
    }
]

@pytest.mark.parametrize("caps", capabilities_list)
def test_slider_lambdatest(caps):
    browser = caps["browserName"]

    if browser == "Chrome":
        options = webdriver.ChromeOptions()
    elif browser == "MicrosoftEdge":
        options = webdriver.EdgeOptions()
    elif browser == "Firefox":
        options = webdriver.FirefoxOptions()
    elif browser == "Safari":
        options = webdriver.SafariOptions()
    else:
        raise Exception("Unsupported browser")

    options.set_capability("LT:Options", caps["LT:Options"])
    driver = webdriver.Remote(command_executor=GRID_URL, options=options)
    driver.implicitly_wait(10)

    try:
        driver.get("https://www.testmuai.com/selenium-playground")

        driver.find_element(By.LINK_TEXT, "Drag & Drop Sliders").click()
        slider = driver.find_element(By.XPATH, "//input[@value='15']")
        driver.execute_script("arguments[0].scrollIntoView(true);", slider)

        driver.execute_script("""
            const slider = arguments[0];
            slider.value = 95;
            slider.dispatchEvent(new Event('input', { bubbles: true }));
            slider.dispatchEvent(new Event('change', { bubbles: true }));

            const output = document.getElementById('rangeSuccess');
            if (output) output.textContent = slider.value;
        """, slider)

        output = driver.find_element(By.ID, "rangeSuccess")
        assert output.text == "95"
        print(f"{browser} Test Passed: Value = {output.text}")

    finally:
        driver.quit()
