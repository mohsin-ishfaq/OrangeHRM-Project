from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class RecruitmentPage(BasePage):
    """Page object for Recruitment module."""
    
    # Menu Locators
    RECRUITMENT_MENU = (By.XPATH, "//span[text()='Recruitment']")
    
    # Candidates List Locators
    ADD_BUTTON = (By.XPATH, "//button[text()=' Add ']")
    
    # Add Candidate Form Locators
    FIRST_NAME = (By.NAME, "firstName")
    MIDDLE_NAME = (By.NAME, "middleName")
    LAST_NAME = (By.NAME, "lastName")
    VACANCY_DROPDOWN = (By.CLASS_NAME, "oxd-select-text")
    EMAIL = (By.XPATH, "//label[text()='Email']/parent::div/following-sibling::div/input")
    SAVE_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    
    # Application Stage Locators
    SHORTLIST_BUTTON = (By.XPATH, "//button[text()=' Shortlist ']")
    REJECT_BUTTON = (By.XPATH, "//button[text()=' Reject ']")
    
    # Shortlist Screen Locators
    NOTES_TEXTAREA = (By.CLASS_NAME, "oxd-textarea")
    SHORTLIST_SAVE_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    
    # Interview Locators
    SCHEDULE_INTERVIEW_BUTTON = (By.XPATH, "//button[text()=' Schedule Interview ']")
    INTERVIEW_TITLE = (By.XPATH, "//label[text()='Interview Title']/parent::div/following-sibling::div/input")
    INTERVIEWER = (By.XPATH, "//label[text()='Interviewer']/parent::div/following-sibling::div//input")
    INTERVIEW_DATE = (By.XPATH, "//label[text()='Date']/parent::div/following-sibling::div//input")
    
    # Status Locators
    MARK_INTERVIEW_PASSED = (By.XPATH, "//button[text()=' Mark Interview Passed ']")
    OFFER_JOB = (By.XPATH, "//button[text()=' Offer Job ']")
    HIRE_BUTTON = (By.XPATH, "//button[text()=' Hire ']")
    
    # Error Locators
    ERROR_MESSAGE = (By.CLASS_NAME, "oxd-input-field-error-message")
    TOAST_ERROR = (By.CLASS_NAME, "oxd-toast-content--error")

    def navigate_to_recruitment(self):
        """Navigate to the Recruitment module."""
        self.click(self.RECRUITMENT_MENU)

    def click_add(self):
        """Click the Add button to add a new candidate."""
        self.click(self.ADD_BUTTON)

    def fill_candidate_details(self, first_name, last_name, email, vacancy_index=2):
        """Fill the candidate details form."""
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.EMAIL, email)
        
        # Select Vacancy
        self.click(self.VACANCY_DROPDOWN)
        time.sleep(1) # Wait for dropdown options
        option_locator = (By.XPATH, f"//div[@role='listbox']//div[{vacancy_index}]")
        self.click(option_locator)

    def click_save(self):
        """Click the Save button."""
        self.click(self.SAVE_BUTTON)

    def click_shortlist(self):
        """Click the Shortlist button."""
        self.click(self.SHORTLIST_BUTTON)

    def fill_shortlist_notes(self, notes):
        """Fill notes on the shortlist screen."""
        self.type_text(self.NOTES_TEXTAREA, notes)

    def click_shortlist_save(self):
        """Click Save on the shortlist screen."""
        self.click(self.SHORTLIST_SAVE_BUTTON)

    def get_error_messages(self):
        """Retrieve any visible error messages."""
        errors = self.driver.find_elements(*self.ERROR_MESSAGE)
        return [e.text for e in errors]

    def get_toast_error(self):
        """Retrieve toast error message if present."""
        try:
            return self.get_text(self.TOAST_ERROR)
        except:
            return None
