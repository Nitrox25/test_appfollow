import allure
from playwright.sync_api import expect

from pages.apps_page import AppsPage


TELEGRAM_APP_URL = "https://play.google.com/store/apps/details?id=org.telegram.messenger"
TELEGRAM_APP_ID = "org.telegram.messenger"
SEARCH_RESULT_TIMEOUT_MS = 20_000


@allure.feature("Apps")
@allure.story("Add a tracked app")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("User can add a Google Play app to the workspace")
def test_user_can_add_google_play_app(authenticated_page) -> None:
    apps_page = AppsPage(authenticated_page)

    with allure.step("Open My apps and reset Telegram test data"):
        apps_page.open()
        apps_page.remove_tracked_app_if_present("Telegram")

    with allure.step("Search Google Play by Telegram store URL"):
        apps_page.search_google_play_app(TELEGRAM_APP_URL)
        expect(apps_page.app_id(TELEGRAM_APP_ID)).to_be_visible(
            timeout=SEARCH_RESULT_TIMEOUT_MS
        )

    with allure.step("Add Telegram to the workspace"):
        apps_page.track_search_result()
        expect(apps_page.app_added_message).to_be_visible()

    with allure.step("Verify Telegram persists in My apps"):
        apps_page.open()
        apps_page.reload()
        expect(apps_page.tracked_app("Telegram")).to_be_visible()
        allure.attach(
            authenticated_page.screenshot(full_page=True),
            name="Telegram tracked in workspace",
            attachment_type=allure.attachment_type.PNG,
        )
