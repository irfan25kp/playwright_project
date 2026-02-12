import pytest
from playwright.sync_api import Page, expect


def test_orangehrm_login(page: Page):
    """
    Test login functionality for OrangeHRM demo site
    URL: https://opensource-demo.orangehrmlive.com/web/index.php/auth/login
    Username: Admin
    Password: admin123
    """
    # Navigate to the login page
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    
    # Wait for the page to load
    page.wait_for_load_state("networkidle")
    
    # Verify we're on the login page by checking the title or a unique element
    expect(page).to_have_title("OrangeHRM")
    
    # Fill in the username
    page.fill('input[name="username"]', "Admin")
    
    # Fill in the password
    page.fill('input[name="password"]', "admin123")
    
    # Click the login button
    page.click('button[type="submit"]')
    
    # Wait for navigation after login
    page.wait_for_load_state("networkidle")
    
    # Verify successful login by checking for dashboard elements
    # The URL should change to the dashboard
    expect(page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")
    
    # Verify dashboard heading is visible
    expect(page.locator("h6.oxd-topbar-header-breadcrumb-module")).to_be_visible()
    
    print("Login test passed successfully!")

def test_orangehrm_functional_1(page: Page):

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    
    # Wait for the page to load
    page.wait_for_load_state("networkidle")
    
    # Verify we're on the login page by checking the title or a unique element
    expect(page).to_have_title("OrangeHRM")
    
    # Fill in the username
    page.fill('input[name="username"]', "Admin")
    
    # Fill in the password
    page.fill('input[name="password"]', "admin123")
    
    # Click the login button
    page.click('button[type="submit"]')
    
    # Wait for navigation after login
    page.wait_for_load_state("networkidle")

    page.click("(//li[@class='oxd-main-menu-item-wrapper'])[1]")

    page.fill("(//input[@class='oxd-input oxd-input--active'])[2]","Admin")

    page.click("(//div[@class='oxd-select-text-input'])[1]")

    expect(page.locator("//span[@class='oxd-topbar-header-breadcrumb']")).to_have_text("AdminUser Management")

    page.wait_for_timeout(5000)




