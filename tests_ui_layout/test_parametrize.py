import pytest
import time

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

@pytest.mark.parametrize('email', ["symonstorozhenko@gmail.com",
                                             pytest.param("ffake@gmail.com", marks=pytest.mark.xfail),
                                             pytest.param("symonstorozhenko@gmail", marks=pytest.mark.xfail)])
@pytest.mark.parametrize('password', ["test123",
                                             pytest.param("test", marks=pytest.mark.xfail),
                                             pytest.param("test124", marks=pytest.mark.xfail)])
def test_user_can_login(page, email, password) -> None:
    page.goto("https://symonstorozhenko.wixsite.com/website-1")
    # Header Log In opens Sign Up. Switch to Log In, then the email form.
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

    #     # login_issue = True
    #     # while login_issue:
    #     #     if not page.locator("[data-testid=\"switchToSignUp\"])"):
    #     #         page.locator("button:has-text(\"Log In\")").click()
    #     #     else:
    #     #         login_issue = False
    #     # time.sleep(0.01)
    #
    #page.locator("button:has-text(Log In)").click()
    #     #page.get_by_test_id("handle-button").click()
    #     page.pause()
    #
    #     #page.get_by_test_id("handle-button").click(timeout=3000) - custom timeout for action
    page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").fill(email)
    page.fill('input:below(:text("Email"))', password)
    #     #alt way to  specify locator. (below, above, near, right-of, left-of)
    # #chaining selector example - "[data-testid='switchToEmailLink'] >> [data-testid='buttonElement']"
    #
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").press("ArrowLeft")
    #     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").fill("symon.storozhenko@gmail.com")
    #     page.get_by_role("textbox", name="Password").click()
    #     page.get_by_role("textbox", name="Password").fill("test123", timeout=2000)
    #     #setting timeout for fill function
    page.get_by_test_id("submit").get_by_test_id("buttonElement").click()
    #     expect(page.get_by_role("button", name="Log in with Email")).to_be_hidden()