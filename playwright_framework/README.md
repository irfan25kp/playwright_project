# Playwright Framework - OrangeHRM Login Test

This project contains automated tests for the OrangeHRM demo application using Playwright and pytest.

## Project Structure

```
playwright_framework/
├── test_sample/
│   ├── conftest.py          # Pytest fixtures and configuration
│   ├── test_login.py        # Login test for OrangeHRM
│   └── test_basic.py        # Basic sample tests
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Setup Instructions

1. **Create and activate virtual environment:**
   ```bash
   python3 -m venv myvenv
   source myvenv/bin/activate  # On macOS/Linux
   # OR
   myvenv\Scripts\activate     # On Windows
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers:**
   ```bash
   playwright install
   ```

## Running Tests

### Run all tests:
```bash
pytest test_sample/ -v
```

### Run only the login test:
```bash
pytest test_sample/test_login.py -v
```

### Run tests in headless mode:
Edit `test_sample/conftest.py` and change `headless=False` to `headless=True`

### Run with specific browser:
The default browser is Chromium. To change it, edit `conftest.py` and modify:
```python
browser = playwright.chromium.launch(...)  # Change to firefox or webkit
```

## Test Details

### OrangeHRM Login Test (`test_login.py`)

**Test URL:** https://opensource-demo.orangehrmlive.com/web/index.php/auth/login

**Credentials:**
- Username: `Admin`
- Password: `admin123`

**Test Steps:**
1. Navigate to the login page
2. Wait for page to load completely
3. Verify page title is "OrangeHRM"
4. Enter username
5. Enter password
6. Click login button
7. Wait for navigation to dashboard
8. Verify successful login by checking:
   - URL changed to dashboard
   - Dashboard header is visible

## Configuration

### Browser Settings (`conftest.py`)

The `conftest.py` file contains a pytest fixture that configures the browser:

- **Browser:** Chromium (can be changed to Firefox or WebKit)
- **Headless Mode:** False (browser window visible)
- **Slow Motion:** 500ms (adds delay between actions for visibility)
- **Viewport:** 1920x1080

### Customization Options:

```python
# Change browser
browser = playwright.firefox.launch(...)  # or webkit

# Enable headless mode
browser = playwright.chromium.launch(headless=True)

# Adjust slow motion (in milliseconds)
browser = playwright.chromium.launch(slow_mo=1000)

# Change viewport size
context = browser.new_context(viewport={"width": 1280, "height": 720})
```

## Dependencies

- **pytest** (8.3.4): Testing framework
- **playwright** (1.58.0): Browser automation library
- **pytest-playwright** (0.6.2): Pytest plugin for Playwright

## Troubleshooting

### Import errors
If you see import errors, make sure:
1. Virtual environment is activated
2. All dependencies are installed: `pip install -r requirements.txt`
3. Playwright browsers are installed: `playwright install`

### Test failures
- Check your internet connection
- Verify the OrangeHRM demo site is accessible
- Ensure credentials are correct (Admin/admin123)
- Try running in headed mode to see what's happening

## Additional Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [pytest Documentation](https://docs.pytest.org/)
- [OrangeHRM Demo Site](https://opensource-demo.orangehrmlive.com/)

## License

This is a sample testing framework for educational purposes.