from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class PIMPage(BasePage):
    """PIM page object for employee management."""
    
    # Locators
    ADD_EMPLOYEE_BUTTON = (By.LINK_TEXT, "Add Employee")
    FIRST_NAME_FIELD = (By.NAME, "firstName")
    LAST_NAME_FIELD = (By.NAME, "lastName")
    EMPLOYEE_ID_FIELD = (By.XPATH, "//label[text()='Employee Id']/parent::div/following-sibling::div/input")
    SAVE_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    SUCCESS_TOAST = (By.ID, "oxd-toaster_1")
    
    # Search Locators
    EMPLOYEE_NAME_SEARCH = (By.XPATH, "//label[text()='Employee Name']/parent::div/following-sibling::div//input")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    TABLE_ROWS = (By.CLASS_NAME, "oxd-table-card")
    
    def click_add_employee(self):
        """Click the Add Employee button."""
        self.click(self.ADD_EMPLOYEE_BUTTON)
        
    def fill_employee_first_name(self, first_name):
        """Fill the first name field."""
        self.type_text(self.FIRST_NAME_FIELD, first_name)
        
    def fill_employee_last_name(self, last_name):
        """Fill the last name field."""
        self.type_text(self.LAST_NAME_FIELD, last_name)
        
    def get_employee_id(self):
        """Get the auto-generated employee ID."""
        return self.find_element(self.EMPLOYEE_ID_FIELD).get_attribute("value")
        
    def click_save_employee(self):
        """Click the Save button."""
        self.click(self.SAVE_BUTTON)
        
    def search_employee_by_name(self, name):
        """Search for an employee by name."""
        self.type_text(self.EMPLOYEE_NAME_SEARCH, name)
        self.click(self.SEARCH_BUTTON)
        
    def is_employee_in_table(self, name):
        """Check if an employee name exists in the search results table."""
        rows = self.driver.find_elements(*self.TABLE_ROWS)
        for row in rows:
            if name in row.text:
                return True
        return False

    def is_employee_id_readonly(self):
        """Verify if the employee ID field is read-only."""
        return self.find_element(self.EMPLOYEE_ID_FIELD).get_attribute("readonly") is not None
