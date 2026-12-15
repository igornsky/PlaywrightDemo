from playwright.async_api import Playwright
from playwright.sync_api import expect, sync_playwright
import pytest

from pom.home_page_elements import HomePage

@pytest.mark.integration
@pytest.mark.regression
def test_about_us_section(login_set_up):
    #browser = playwright.chromium.launch(headless=False)
    page = login_set_up
    page.goto("https://symonstorozhenko.wixsite.com/website-1")
    home_page = HomePage(page)
    expect(home_page.celebrate_header).to_be_visible()
    expect(home_page.celeabrate_body).to_be_visible()

@pytest.mark.skip("no need to test this")
def test_about_us_section_2(login_set_up):
    #browser = playwright.chromium.launch(headless=False)
    page = login_set_up
    page.goto("https://symonstorozhenko.wixsite.com/website-1")
    home_page = HomePage(page)
    expect(home_page.celebrate_header).to_be_visible()
    expect(home_page.celeabrate_body).to_be_visible()

@pytest.mark.xfail(reason="flaky")
def test_about_us_section_3(login_set_up):
    #browser = playwright.chromium.launch(headless=False)
    page = login_set_up
    page.goto("https://symonstorozhenko.wixsite.com/website-1")
    home_page = HomePage(page)
    expect(home_page.celebrate_header).to_be_visible()
    expect(home_page.celeabrate_body).to_be_visible()


# with sync_playwright() as playwright:
#     about_us_section(playwright)