import re

from playwright.sync_api import Locator, Page


class AppsPage:
    APP_OVERVIEW_TIMEOUT_MS = 20_000

    def __init__(self, page: Page) -> None:
        self.page = page
        self.my_apps_link = page.get_by_role("link", name=re.compile(r"^My apps\s+\d+$"))
        self.workspace_search_input = page.get_by_placeholder("Search by app name")
        self.app_attributes = page.get_by_text("App attributes", exact=True)

    def open(self) -> None:
        self.my_apps_link.click()
        self.workspace_search_input.wait_for(state="visible")

    def search_app(self, app_name: str) -> None:
        self.workspace_search_input.fill(app_name)

    def app(self, app_name: str) -> Locator:
        return self.page.get_by_text(app_name, exact=True)

    def open_app(self, app_name: str) -> None:
        self.app(app_name).click()

    def wait_for_app_overview(self) -> None:
        self.app_attributes.wait_for(
            state="visible", timeout=self.APP_OVERVIEW_TIMEOUT_MS
        )
