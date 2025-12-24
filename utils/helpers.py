"""
Helper utilities for explicit waits and common interactions
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config import DEFAULT_TIMEOUT

def wait_for_element_to_be_visible(driver, locator, timeout=DEFAULT_TIMEOUT):
    """Wait for an element to be visible on the page."""
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))

def wait_for_element_to_be_clickable(driver, locator, timeout=DEFAULT_TIMEOUT):
    """Wait for an element to be clickable."""
    return WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))

def wait_for_element_to_be_present(driver, locator, timeout=DEFAULT_TIMEOUT):
    """Wait for an element to be present in the DOM."""
    return WebDriverWait(driver, timeout).until(EC.presence_of_element_located(locator))
