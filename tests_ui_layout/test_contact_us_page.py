from playwright.sync_api import Playwright, sync_playwright, expect
from pom.contact_us_ui import ContactUsPage
import pytest

@pytest.mark.integration
def test_submit_form(login_set_up) -> None:
   # browser = playwright.chromium.launch(headless=False)
    #context = browser.new_context()
    page = login_set_up
    contact_page = ContactUsPage(page)
    contact_page.navigate()
    contact_page.submit_form("Test Testoff", "12 Main str", "123@mail.com","1234567", "test message" )
    page.pause()

# WHEN PYTEST is installed 2 lines below are no needed !!!
# with sync_playwright() as playwright:
#     test_submit_form(playwright)