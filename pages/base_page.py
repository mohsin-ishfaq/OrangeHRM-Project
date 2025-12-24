from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config import DEFAULT_TIMEOUT

class BasePage:
    """Base class for all page objects."""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)
    
    def find_element(self, locator):
        """Find an element with explicit wait."""
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def click(self, locator):
        """Click on an element with explicit wait."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
    
    def type_text(self, locator, text):
        """Type text into an element with explicit wait."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator):
        """Get text from an element."""
        return self.find_element(locator).text

    def wait_for_element(self, locator):
        """Wait for an element to be visible."""
        return self.wait.until(EC.visibility_of_element_located(locator))
