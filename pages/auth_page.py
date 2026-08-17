from playwright.sync_api import Page


class AuthPage:
    URL = "https://watch.appfollow.io/login"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.email_input = page.get_by_placeholder("Your work email")
        self.password_input = page.locator('input[type="password"]')
        self.submit_button = page.get_by_role("button", name="Log in with email")

    def login(self, email: str, password: str) -> None:
        self.page.goto(self.URL, wait_until="domcontentloaded")
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.submit_button.click()
        self.page.get_by_role("link", name="My apps").wait_for(state="visible")
