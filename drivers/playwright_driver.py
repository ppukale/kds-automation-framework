from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
from utils.logger import get_logger

logger = get_logger(__name__)


class PlaywrightDriver:
    def __init__(self, headless: bool = False, browser_type: str = "chromium"):
        self._playwright = None
        self._browser: Browser = None
        self._context: BrowserContext = None
        self.page: Page = None
        self.headless = headless
        self.browser_type = browser_type

    def start(self) -> "PlaywrightDriver":
        self._playwright = sync_playwright().start()
        launcher = getattr(self._playwright, self.browser_type)
        self._browser = launcher.launch(headless=self.headless)
        self._context = self._browser.new_context(
            viewport={"width": 1920, "height": 1080},
            record_video_dir="reports/videos" if not self.headless else None,
        )
        self.page = self._context.new_page()
        logger.info(f"Playwright {self.browser_type} browser started (headless={self.headless})")
        return self

    def stop(self) -> None:
        if self._context:
            self._context.close()
        if self._browser:
            self._browser.close()
        if self._playwright:
            self._playwright.stop()
        logger.info("Playwright browser stopped")

    def __enter__(self):
        return self.start()

    def __exit__(self, *args):
        self.stop()
