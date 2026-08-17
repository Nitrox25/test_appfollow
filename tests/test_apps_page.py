import allure
from playwright.sync_api import expect

from pages.apps_page import AppsPage
from test_data.apps import TELEGRAM


@allure.feature("Apps")
@allure.story("Add a tracked app")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("User can add a Google Play app to the workspace")
def test_user_can_add_google_play_app(authenticated_page) -> None:
    apps_page = AppsPage(authenticated_page)

    with allure.step("Open My apps and reset Telegram test data"):
        apps_page.open()
        apps_page.remove_tracked_app_if_present(TELEGRAM.name)

    with allure.step("Search Google Play by Telegram store URL"):
        apps_page.search_google_play_app(TELEGRAM.store_url)
        apps_page.wait_for_search_result(TELEGRAM.store_id)

    with allure.step("Add Telegram to the workspace"):
        apps_page.track_search_result()
        expect(apps_page.app_added_message).to_be_visible()

    with allure.step("Verify Telegram persists in My apps"):
        apps_page.open()
        apps_page.reload()
        expect(apps_page.tracked_app(TELEGRAM.name)).to_be_visible()
        allure.attach(
            authenticated_page.screenshot(full_page=True),
            name="Telegram tracked in workspace",
            attachment_type=allure.attachment_type.PNG,
        )
