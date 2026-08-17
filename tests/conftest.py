import os
from collections.abc import Generator

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Browser, Page

from pages.auth_page import AuthPage


load_dotenv()


@pytest.fixture
def authenticated_page(browser: Browser) -> Generator[Page, None, None]:
    email = os.getenv("APPFOLLOW_EMAIL")
    password = os.getenv("APPFOLLOW_PASSWORD")
    if not email or not password:
        pytest.fail(
            "APPFOLLOW_EMAIL and APPFOLLOW_PASSWORD must be set in .env or the environment."
        )

    context = browser.new_context(
        viewport={"width": 1440, "height": 900},
    )
    try:
        page = context.new_page()
        AuthPage(page).login(email, password)
        yield page
    finally:
        context.close()
