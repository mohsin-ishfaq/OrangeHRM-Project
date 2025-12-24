from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AdminPage(BasePage):
    """Admin page object for OrangeHRM."""
    
    # Locators
    USER_MANAGEMENT_MENU = (By.XPATH, "//span[text()='User Management ']")
    ADD_USER_BUTTON = (By.CSS_SELECTOR, "button.oxd-button--secondary")
    
    def is_on_admin_page(self):
        """Verify if the Admin page is loaded."""
        return "viewAdminModule" in self.driver.current_url
