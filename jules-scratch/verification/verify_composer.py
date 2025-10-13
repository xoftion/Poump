import time
from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    time.sleep(10)
    page.goto("http://localhost:3000/login")
    page.get_by_label("Email").fill("m@example.com")
    page.get_by_label("Password").fill("password")
    page.get_by_role("button", name="Sign in").click()
    page.wait_for_url("http://localhost:3000/dashboard")
    page.goto("http://localhost:3000/dashboard/composer")
    page.screenshot(path="jules-scratch/verification/composer.png")
    browser.close()

with sync_playwright() as playwright:
    run(playwright)