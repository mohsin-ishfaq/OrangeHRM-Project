import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage
from utils.config import VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD

def test_add_employee_empty_first_name(driver):
    """Verify 'Required' error when first name is missing."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD)
    
    dashboard_page = DashboardPage(driver)
    dashboard_page.navigate_to_pim()
    
    pim_page = PIMPage(driver)
    pim_page.click_add_employee()
    pim_page.fill_employee_last_name("Test")
    pim_page.click_save_employee()
    
    # Validation message check
    assert "Required" in driver.page_source, "Validation error for missing first name not found"

def test_add_employee_empty_last_name(driver):
    """Verify 'Required' error when last name is missing."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD)
    
    dashboard_page = DashboardPage(driver)
    dashboard_page.navigate_to_pim()
    
    pim_page = PIMPage(driver)
    pim_page.click_add_employee()
    pim_page.fill_employee_first_name("Auto")
    pim_page.click_save_employee()
    
    assert "Required" in driver.page_source, "Validation error for missing last name not found"

def test_add_employee_special_chars_in_name(driver):
    """Verify names with special characters are accepted."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD)
    
    dashboard_page = DashboardPage(driver)
    dashboard_page.navigate_to_pim()
    
    pim_page = PIMPage(driver)
    pim_page.click_add_employee()
    pim_page.fill_employee_first_name("Jöhn@")
    pim_page.fill_employee_last_name("Doe!")
    pim_page.click_save_employee()
    
    assert "viewPersonalDetails" in driver.current_url, "Special characters in name were rejected"

def test_login_with_whitespaces(driver):
    """Test login behavior with whitespaces in credentials."""
    login_page = LoginPage(driver)
    # The demo site usually trims or rejects whitespaces depending on implementation
    login_page.login(f" {VALID_ADMIN_USERNAME} ", f" {VALID_ADMIN_PASSWORD} ")
    
    # If it fails, we expect the error message
    if "dashboard" not in driver.current_url:
        assert login_page.get_error_message() == "Invalid credentials", "Whitespace login did not show expected error"
