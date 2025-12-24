from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    """Login page object for OrangeHRM."""
    
    # Locators
    USERNAME_FIELD = (By.NAME, "username")
    PASSWORD_FIELD = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button.oxd-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "p.oxd-alert-content-text")
    REQUIRED_FIELD_ERROR = (By.XPATH, "//span[contains(@class, 'oxd-input-field-error-message')]")
    
    def enter_username(self, username):
        """Enter username into the username field."""
        self.type_text(self.USERNAME_FIELD, username)
        
    def enter_password(self, password):
        """Enter password into the password field."""
        self.type_text(self.PASSWORD_FIELD, password)
        
    def click_login(self):
        """Click the login button."""
        self.click(self.LOGIN_BUTTON)
        
    def login(self, username, password):
        """Perform a full login flow."""
        if username:
            self.enter_username(username)
        if password:
            self.enter_password(password)
        self.click_login()
        
    def get_error_message(self):
        """Get the error message text from the alert."""
        return self.get_text(self.ERROR_MESSAGE)

    def get_field_validation_error(self):
        """Get validation error for empty fields."""
        return self.get_text(self.REQUIRED_FIELD_ERROR)
