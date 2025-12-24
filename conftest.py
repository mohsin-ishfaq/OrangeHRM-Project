import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from utils.config import BASE_URL

@pytest.fixture(scope="function")
def driver():
    """
    Pytest fixture to initialize and quit the Selenium WebDriver.
    """
    chrome_options = Options()
    # chrome_options.add_argument("--headless")  # Run in non-headless mode as requested
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=chrome_options)
    driver.get(BASE_URL)
    
    yield driver
    
    driver.quit()
