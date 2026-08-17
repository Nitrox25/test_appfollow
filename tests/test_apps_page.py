import allure
from playwright.sync_api import expect

from pages.apps_page import AppsPage
from test_data.apps import INSTAGRAM


@allure.feature("Apps")
@allure.story("Find a tracked app")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("User can find a tracked app and open its overview")
def test_user_can_find_tracked_app_and_open_overview(authenticated_page) -> None:
    apps_page = AppsPage(authenticated_page)

    with allure.step("Open My apps"):
        apps_page.open()

    with allure.step("Find Instagram in the workspace"):
        apps_page.search_app(INSTAGRAM.name)
        expect(apps_page.app(INSTAGRAM.name)).to_be_visible()

    with allure.step("Open Instagram overview"):
        apps_page.open_app(INSTAGRAM.name)
        apps_page.wait_for_app_overview()
        allure.attach(
            authenticated_page.screenshot(full_page=True),
            name="Instagram overview",
            attachment_type=allure.attachment_type.PNG,
        )
