import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage
from utils.config import VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD

def test_add_new_employee(driver):
    """Test adding a new employee in PIM module."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD)
    
    dashboard_page = DashboardPage(driver)
    dashboard_page.navigate_to_pim()
    
    pim_page = PIMPage(driver)
    pim_page.click_add_employee()
    pim_page.fill_employee_first_name("Auto")
    pim_page.fill_employee_last_name("Test")
    pim_page.click_save_employee()
    
    # Verification - checking if we are on the personal details page of the new employee
    assert "viewPersonalDetails" in driver.current_url, "Failed to save new employee"

def test_search_existing_employee(driver):
    """Search for an existing employee and verify results."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD)
    
    dashboard_page = DashboardPage(driver)
    dashboard_page.navigate_to_pim()
    
    pim_page = PIMPage(driver)
    # Using a common name from the demo or the one we just added
    pim_page.search_employee_by_name("Rebecca")
    assert pim_page.is_employee_in_table("Rebecca"), "Employee search failed to find Rebecca"

def test_employee_id_auto_generated(driver):
    """Verify employee ID is auto-generated and read-only."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD)
    
    dashboard_page = DashboardPage(driver)
    dashboard_page.navigate_to_pim()
    
    pim_page = PIMPage(driver)
    pim_page.click_add_employee()
    
    emp_id = pim_page.get_employee_id()
    assert emp_id != "", "Employee ID was not auto-generated"
    assert pim_page.is_employee_id_readonly(), "Employee ID field should be read-only"
