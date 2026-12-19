from playwright.sync_api import sync_playwright


class BrowserSetup:

    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None

    def start_browser(self):

        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.launch(
            headless=False
        )

        self.page = self.browser.new_page()

        self.page.goto(
            "https://testautomationpractice.blogspot.com/"
        )

        self.page.wait_for_load_state("domcontentloaded")

        self.page.set_default_timeout(10000)

        print("Browser opened successfully")

        return self.page

    def close_browser(self):

        if self.browser:
            self.browser.close()

        if self.playwright:
            self.playwright.stop()

        print("Browser closed successfully")