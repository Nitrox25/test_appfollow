import re

from playwright.sync_api import Locator, Page, TimeoutError as PlaywrightTimeoutError


class AppsPage:
    SEARCH_RESULT_TIMEOUT_MS = 20_000




    def __init__(self, page: Page) -> None:
        self.page = page
        self.my_apps_link = page.get_by_role("link", name=re.compile(r"^My apps\s+\d+$"))
        self.start_add_app_button = page.get_by_test_id("page-header").get_by_role(
            "button", name="Add app", exact=True
        )
        self.add_search_result_button = page.get_by_role(
            "button", name="Add app", exact=True
        )
        self.google_play_button = page.get_by_role("button", name="Google Play", exact=True)
        self.search_input = page.get_by_placeholder(
            "Enter app name, developer, or direct store link"
        )
        self.workspace_search_input = page.get_by_placeholder("Search by app name")
        self.search_button = page.get_by_role("button", name="Search", exact=True)
        self.app_added_message = page.get_by_text("App added!", exact=True)

    def open(self) -> None:
        self.my_apps_link.click()
        self.start_add_app_button.wait_for(state="visible")

    def search_google_play_app(self, app_url: str) -> None:
        self.start_add_app_button.click()
        self.google_play_button.click()
        self.search_input.fill(app_url)
        self.search_button.click()

    def app_id(self, app_id: str) -> Locator:
        return self.page.get_by_text(app_id, exact=True)

    def wait_for_search_result(self, app_id: str) -> None:
        self.app_id(app_id).wait_for(
            state="visible", timeout=self.SEARCH_RESULT_TIMEOUT_MS
        )

    def track_search_result(self) -> None:
        self.add_search_result_button.click()

    def remove_tracked_app_if_present(self, app_name: str) -> None:
        self.workspace_search_input.fill(app_name)
        app = self.tracked_app(app_name)
        try:
            app.wait_for(state="visible", timeout=10_000)
        except PlaywrightTimeoutError:
            self.workspace_search_input.clear()
            return

        card = app.locator("xpath=ancestor::div[4]")
        card.hover()
        # AppFollow's icon-only remove action has no accessible name.
        card.locator("button").nth(2).click()
        self.page.get_by_text("Remove app", exact=True).wait_for(state="visible")
        self.page.get_by_role("button", name="Yes", exact=True).click()
        self.page.get_by_text("App removed!", exact=True).wait_for(state="visible")

    def reload(self) -> None:
        self.page.reload(wait_until="domcontentloaded")

    def tracked_app(self, app_name: str) -> Locator:
        return self.page.get_by_text(app_name, exact=True)
