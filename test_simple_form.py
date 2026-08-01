import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

USERNAME = "p82530927"
ACCESS_KEY = "LT_JXB0ayuU4A26Rhw5owVHWwQ00caR2h8jFGIsAhB0y3lMFvD"
GRID_URL = f"https://{USERNAME}:{ACCESS_KEY}@hub.lambdatest.com/wd/hub"

@pytest.mark.parametrize("browser_name, browser_version, platform", [
    ("Chrome", "128.0", "Windows 10"),
    ("MicrosoftEdge", "127.0", "macOS Ventura"),
    ("Firefox", "130.0", "Windows 11"),
])
def test_simple_form_demo(browser_name, browser_version, platform):
    # Create options object based on browser
    if browser_name == "Chrome":
        options = webdriver.ChromeOptions()
    elif browser_name == "MicrosoftEdge":
        options = webdriver.EdgeOptions()
    elif browser_name == "Firefox":
        options = webdriver.FirefoxOptions()
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    # LambdaTest capabilities
    lt_options = {
        "platformName": platform,
        "browserVersion": browser_version,
        "project": "Selenium Python 101",
        "build": "Simple Form Demo Test",
        "name": f"{browser_name} - {platform}",
        "selenium_version": "4.0.0",
        "w3c": True,
        "network": True,
        "video": True,
        "console": True,
        "visual": True
    }

    # Add LT:Options to the browser options
    options.set_capability("LT:Options", lt_options)

    # Create driver
    driver = webdriver.Remote(command_executor=GRID_URL, options=options)

    try:
        # Step 1-2
        driver.get("https://www.testmuai.com/selenium-playground")
        driver.find_element(By.LINK_TEXT, "Simple Form Demo").click()

        # Step 3: Validate URL
        assert "simple-form-demo" in driver.current_url

        # Step 4-5
        message = "Welcome to LambdaTest"
        driver.find_element(By.ID, "user-message").send_keys(message)

        # Step 6
        driver.find_element(By.ID, "showInput").click()

        # Step 7
        output = driver.find_element(By.ID, "message").text
        assert output == message
        print("✅ Message displayed correctly:", output)

    finally:
        driver.quit()
