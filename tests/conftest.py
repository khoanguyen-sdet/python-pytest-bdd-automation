import os
import pytest
from playwright.sync_api import Page


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("BASE_URL", "https://www.saucedemo.com")


@pytest.fixture
def configured_page(page: Page) -> Page:
    page.set_default_timeout(10_000)
    return page
