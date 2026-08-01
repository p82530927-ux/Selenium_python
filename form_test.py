from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

USERNAME = "p82530927"
ACCESS_KEY = "LT_JXB0ayuU4A26Rhw5owVHWwQ00caR2h8jFGIsAhB0y3lMFvD"
GRID_URL = f"https://{USERNAME}:{ACCESS_KEY}@hub.lambdatest.com/wd/hub"

browsers = [
    {"browserName": "Chrome", "browserVersion": "128.0", "platform": "Windows 10"},
    {"browserName": "MicrosoftEdge", "browserVersion": "127.0", "platform": "macOS Ventura"},
    {"browserName": "Firefox", "browserVersion": "130.0", "platform": "Windows 11"},
    {"browserName": "Safari", "browserVersion": "latest", "platform": "macOS Sonoma"}
]

@pytest.mark.parametrize("browser_config", browsers)
def test_form_submit_lambdatest(browser_config):
    browser = browser_config["browserName"]
    version = browser_config["browserVersion"]
    platform = browser_config["platform"]

    # Driver options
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

    lt_options = {
        "platformName": platform,
        "browserVersion": version,
        "build": "Input Form Submit - Python",
        "name": f"Form Submit - {browser} on {platform}",
        "selenium_version": "4.0.0",
        "console": True,
        "network": True,
        "video": True,
        "visual": True
    }

    options.set_capability("LT:Options", lt_options)

    driver = webdriver.Remote(command_executor=GRID_URL, options=options)
    driver.implicitly_wait(10)

    try:
        driver.get("https://www.testmuai.com/selenium-playground")
        driver.find_element(By.LINK_TEXT, "Input Form Submit").click()

        submit_btn = driver.find_element(By.XPATH, "//button[normalize-space()='Submit']")
        submit_btn.click()

        name_field = driver.find_element(By.ID, "name")
        validation_msg = driver.execute_script("return arguments[0].validationMessage;", name_field)
        assert "Please fill out this field." in validation_msg

        driver.execute_script("arguments[0].scrollIntoView(true);", name_field)
        name_field.send_keys("John Doe")
        driver.find_element(By.ID, "inputEmail4").send_keys("john@example.com")
        driver.find_element(By.ID, "inputPassword4").send_keys("Password123")
        driver.find_element(By.ID, "company").send_keys("LambdaTest")
        driver.find_element(By.ID, "websitename").send_keys("https://lambdatest.com")
        driver.find_element(By.NAME, "country").send_keys("United States")
        driver.find_element(By.ID, "inputCity").send_keys("New York")
        driver.find_element(By.ID, "inputAddress1").send_keys("123 5th Ave")
        driver.find_element(By.ID, "inputAddress2").send_keys("Suite 100")
        driver.find_element(By.ID, "inputState").send_keys("NY")
        driver.find_element(By.ID, "inputZip").send_keys("10001")

        submit_btn.click()

        success_locator = (By.XPATH, "//p[@class='success-msg hidden']")
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(success_locator))
        success_msg = driver.find_element(*success_locator).text
        print(f"{browser} ✅ Success: {success_msg}")
        assert "Thanks for contacting us" in success_msg

    finally:
        driver.quit()
