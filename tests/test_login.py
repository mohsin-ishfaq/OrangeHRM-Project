import pytest
import time 
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.config import (
    VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD,
    VALID_ESS_USERNAME, VALID_ESS_PASSWORD,
    INVALID_USERNAME, INVALID_PASSWORD
)

def test_valid_admin_login(driver):
    """Log in as Admin and verify dashboard loads."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD)
    
    dashboard_page = DashboardPage(driver)
    assert dashboard_page.is_welcome_visible(), "Dashboard failed to load for Admin"

def test_valid_ess_login(driver):
    """Log in as ESS user and verify access."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ESS_USERNAME, VALID_ESS_PASSWORD)
    time.sleep(5)
    
    dashboard_page = DashboardPage(driver)
    assert dashboard_page.is_welcome_visible(), "Dashboard failed to load for ESS user"

def test_invalid_username(driver):
    """Verify error message for invalid username."""
    login_page = LoginPage(driver)
    login_page.login(INVALID_USERNAME, VALID_ADMIN_PASSWORD)
    assert login_page.get_error_message() == "Invalid credentials", "Error message mismatch for invalid username"

def test_invalid_password(driver):
    """Verify error message for invalid password."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ADMIN_USERNAME, INVALID_PASSWORD)
    assert login_page.get_error_message() == "Invalid credentials", "Error message mismatch for invalid password"

def test_empty_username(driver):
    """Verify 'Required' validation for empty username."""
    login_page = LoginPage(driver)
    login_page.login("", VALID_ADMIN_PASSWORD)
    assert login_page.get_field_validation_error() == "Required", "Required validation missing for username"

def test_empty_password(driver):
    """Verify 'Required' validation for empty password."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ADMIN_USERNAME, "")
    assert login_page.get_field_validation_error() == "Required", "Required validation missing for password"

def test_empty_username_and_password(driver):
    """Verify 'Required' validation for both empty fields."""
    login_page = LoginPage(driver)
    login_page.login("", "")
    # Check that validation appears (usually multiple elements, we check the first one)
    assert login_page.get_field_validation_error() == "Required", "Required validation missing for empty fields"
