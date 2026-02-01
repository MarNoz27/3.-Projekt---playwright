import pytest
from playwright.sync_api import expect

# Sadu testů vytvořil Martin Nožička

# test pro ověření načtení webové stránky
def test_homepage_load_playwright(page):
    URL_PLAYWRIGHT = "https://playwright.dev"
    page.goto(URL_PLAYWRIGHT)

    assert "Playwright" in page.title()

# test, kdy se zkouší přechod na další stránku webu
def test_next_page_get_started(page):
    URL_PLAYWRIGHT = "https://playwright.dev"
    page.goto(URL_PLAYWRIGHT)
    page.get_by_role("link", name="Get started").click()

    heading = page.get_by_role("heading", name="Installation")
    expect(heading).to_be_visible()

 # test ověřuje, že se zobrazí výsledek
def test_search_page_python(page):
    URL_PLAYWRIGHT = "https://playwright.dev"
    page.goto(URL_PLAYWRIGHT)
    page.get_by_role("button", name="Search").click()

    search_input = page.get_by_role("searchbox")
    search_input.fill("Python")

    result = page.locator(".DocSearch-Hit-title", has_text="Python").first
    expect(result).to_be_visible()