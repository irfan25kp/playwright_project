import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def page():
    """
    Pytest fixture that provides a Playwright page instance for each test.
    The browser is launched in headed mode by default.
    """
    with sync_playwright() as playwright:
        # Launch browser (you can change to chromium, firefox, or webkit)
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        
        # Create a new browser context
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080}
        )
        
        # Create a new page
        page = context.new_page()
        
        # Yield the page to the test
        yield page
        
        # Cleanup: close the page, context, and browser
        page.close()
        context.close()
        browser.close()

# Made with Bob
