from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class DashboardPage(BasePage):
    """Dashboard page object for OrangeHRM."""
    
    # Locators
    USER_DROPDOWN = (By.CLASS_NAME, "oxd-userdropdown-name")
    LOGOUT_LINK = (By.LINK_TEXT, "Logout")
    PIM_MENU = (By.XPATH, "//a[contains(@href, 'viewPimModule')]")
    ADMIN_MENU = (By.XPATH, "//a[contains(@href, 'viewAdminModule')]")
    LEAVE_MENU = (By.XPATH, "//a[contains(@href, 'viewLeaveModule')]")
    SIDE_MENU_ITEMS = (By.CLASS_NAME, "oxd-main-menu-item")
    
    def is_welcome_visible(self):
        """Check if the user dropdown (welcome message) is visible."""
        return self.wait_for_element(self.USER_DROPDOWN).is_displayed()
        
    def logout(self):
        """Perform logout."""
        self.click(self.USER_DROPDOWN)
        self.click(self.LOGOUT_LINK)
        
    def navigate_to_pim(self):
        """Navigate to the PIM module."""
        self.click(self.PIM_MENU)
        
    def navigate_to_admin(self):
        """Navigate to the Admin module."""
        self.click(self.ADMIN_MENU)

    def is_admin_menu_visible(self):
        """Check if Admin menu is visible in the sidebar."""
        try:
            return self.driver.find_element(*self.ADMIN_MENU).is_displayed()
        except:
            return False

    def get_all_menu_names(self):
        """Get names of all visible menu items."""
        elements = self.driver.find_elements(*self.SIDE_MENU_ITEMS)
        return [el.text for el in elements]
