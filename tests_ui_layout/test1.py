import time
import pytest

from playwright.sync_api import Playwright, sync_playwright, expect

@pytest.mark.smoke
def test_run(login_set_up) -> None:
    page = login_set_up
#     page.wait_for_selector("button:has-text(\"Log In\")")
#     if page.locator("'Log In'").is_visible():
#         page.locator("'Log In'").click()
#
#     # login_issue = True
#     # while login_issue:
#     #     if not page.locator("[data-testid=\"switchToSignUp\"])"):
#     #         page.locator("button:has-text(\"Log In\")").click()
#     #     else:
#     #         login_issue = False
#     # time.sleep(0.01)
#
#     #page.locator("text=Log In").click()
#     #page.locator("button:has-text(Log In)").click()
#     #page.get_by_test_id("handle-button").click()
#     page.pause()
#
#     #page.get_by_test_id("handle-button").click(timeout=3000) - custom timeout for action
#     page.get_by_test_id("signUp.switchToSignUp").click()
#     page.get_by_role("button", name="Log in with Email").click()
#     page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email").fill("symonstorozhenko@gmail.com")
#     #page.fill('input:below(:text("Email"))', "test")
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
#     page.get_by_test_id("submit").get_by_test_id("buttonElement").click()
#     expect(page.get_by_role("button", name="Log in with Email")).to_be_hidden()
    # timeout for expect - pass as an argument to_be_hidden(timeout=2000)

  #  page.get_by_text("FAQ", exact=True).click()

    page.locator("text='Shop Women'").click()
#xpath usage - with the class title - //div[contains(@class, 'ejYUwA t1Z_7C')]
    #playwright.$("text=Shop")
    #playwright.$(":nth-match(:text('Shop'), 1)") (2 matching shops)
    #playwright.$(":nth-match(button, 2)")

    #xpath playwright.$("xpath=//*[@id='comp-kqx7ocfp1label']")
    #xpath is not reliable, cause it's depends on DOM and developers can ruin xpath easily by adding any element

    page.get_by_text("Shoes").wait_for()
    # wait for the shop content instead of networkidle; Wix keeps background requests open

    print("success")

    good = page.get_by_text('Shoes').text_content()

    assert good == 'Shoes'

    expect(page.get_by_text('Shoes')).to_have_text('Shoes')

    #locators: 'text=Log In';

    all_links = page.get_by_role("link").all()
    for link in all_links:
        if "$85" in link.text_content():
            assert 'Socks' not in link.text_content() and 'notebook' not in link.text_content()

    page.pause()

    # ---------------------
    # context.close()
    # browser.close()


# with sync_playwright() as playwright:
#     run(playwright)
