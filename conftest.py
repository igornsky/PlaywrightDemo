import os

import pytest
from playwright.sync_api import Playwright, TimeoutError as PlaywrightTimeoutError, expect

import utils.secret_config

try:
    PASSWORD = os.environ['PASSWORD']
except KeyError:
    import utils.secret_config
    PASSWORD = utils.secret_config.PASSWORD


@pytest.fixture(scope="session")
def set_up(browser):
    #browser = page.chromium.launch(headless=False)
    #browser = playwright.chromium.launch(headless=False, slow_mo=500) - slower execution
    context = browser.new_context()
    page = context.new_page()
    # page.set_default_timeout(2000) - timeout for whole scenario

    #time.sleep(2) - thread sleep analog
    # "https://symonstorozhenko.wixsite.com/website-1"
    page.goto("https://symonstorozhenko.wixsite.com/website-1")
    page.set_default_timeout(3000)

    yield page
    page.close()


@pytest.fixture(scope="session")
def login_set_up(set_up):
    page = set_up
    # The header control opens the Sign Up dialog. Switch to Log In, then email.
    header_login = page.get_by_test_id("handle-button")
    member_login = page.get_by_test_id("signUp.switchToSignUp")
    header_login.click()
    try:
        member_login.wait_for(state="visible", timeout=8000)
    except PlaywrightTimeoutError:
        header_login.click()
        member_login.wait_for(state="visible", timeout=15000)
    member_login.click()
    page.get_by_role("button", name="Log in with Email").click(timeout=15000)

    page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").fill(
        "symonstorozhenko@gmail.com",
        timeout=15000,
    )
    page.get_by_role("textbox", name="Password").click()
    #page.get_by_role("textbox", name="Password").fill(utils.secret_config.PASSWORD, timeout=2000)
    page.get_by_role("textbox", name="Password").fill(PASSWORD)

    #setting timeout for fill function
    page.get_by_test_id("submit").get_by_test_id("buttonElement").click()
    expect(page.get_by_role("button", name="Log in with Email")).to_be_hidden()
        # browser = page.chromium.launch(headless=False)
        # browser = playwright.chromium.launch(headless=False, slow_mo=500) - slower execution
        # context = browser.new_context()
        # page = context.new_page()
        # page.set_default_timeout(2000) - timeout for whole scenario

        # time.sleep(2) - thread sleep analog



    @pytest.fixture
    def go_to_new_collection_page(page):
        # browser = page.chromium.launch(headless=False)
        # browser = playwright.chromium.launch(headless=False, slow_mo=500) - slower execution
        # context = browser.new_context()
        # page = context.new_page()
        # page.set_default_timeout(2000) - timeout for whole scenario

        # time.sleep(2) - thread sleep analog

        page.goto("new-collection")
        page.wait_for_load_state("networkidle")

    yield page
