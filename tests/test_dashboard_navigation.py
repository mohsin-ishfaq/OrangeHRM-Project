import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.config import VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD, VALID_ESS_USERNAME, VALID_ESS_PASSWORD

def test_admin_sees_all_menus(driver):
    """Verify Admin can see core menu items."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD)
    
    dashboard_page = DashboardPage(driver)
    menus = dashboard_page.get_all_menu_names()
    assert "Admin" in menus, "Admin menu not visible for Admin user"
    assert "PIM" in menus, "PIM menu not visible for Admin user"
    assert "Leave" in menus, "Leave menu not visible for Admin user"

def test_ess_user_cannot_access_admin(driver):
    """Verify ESS user does not see the Admin menu."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ESS_USERNAME, VALID_ESS_PASSWORD)
    
    dashboard_page = DashboardPage(driver)
    assert not dashboard_page.is_admin_menu_visible(), "Admin menu should NOT be visible for ESS user"

def test_logout_redirects_to_login(driver):
    """Verify logout redirects back to the login page."""
    login_page = LoginPage(driver)
    login_page.login(VALID_ADMIN_USERNAME, VALID_ADMIN_PASSWORD)
    
    dashboard_page = DashboardPage(driver)
    dashboard_page.logout()
    
    assert "login" in driver.current_url, "Logout did not redirect to login page"
