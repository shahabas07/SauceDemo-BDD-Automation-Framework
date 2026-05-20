"""
WebDriver Factory — creates and configures browser driver instances.

Strategy (Chrome):
  1. Use Selenium 4.6+ built-in Selenium Manager (no explicit Service path).
     Selenium Manager auto-downloads / locates the correct chromedriver.
  2. If that fails, fall back to locating the real 'chromedriver' binary
     inside the ~/.wdm cache (exact filename match, not glob).

Only explicit waits are used; implicit waits are disabled.
"""

import os
import glob

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

from utils.config import Config


class DriverFactory:
    """Factory class that returns a ready-to-use WebDriver instance."""

    @staticmethod
    def get_driver(browser: str = Config.BROWSER, headless: bool = Config.HEADLESS) -> webdriver.Remote:
        """
        Creates and returns a WebDriver instance for the given browser.

        Args:
            browser: One of 'chrome', 'firefox', 'edge'
            headless: Run browser in headless mode if True

        Returns:
            Configured WebDriver instance
        """
        browser = browser.lower()

        if browser == "chrome":
            driver = DriverFactory._get_chrome_driver(headless)
        elif browser == "firefox":
            driver = DriverFactory._get_firefox_driver(headless)
        elif browser == "edge":
            driver = DriverFactory._get_edge_driver(headless)
        else:
            raise ValueError(f"Unsupported browser: '{browser}'. Choose chrome, firefox, or edge.")

        # Global settings
        driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        driver.implicitly_wait(Config.IMPLICIT_WAIT)  # Must be 0 — explicit waits only
        driver.maximize_window()
        return driver

    # ------------------------------------------------------------------
    # Private browser builders
    # ------------------------------------------------------------------

    @staticmethod
    def _get_chrome_driver(headless: bool) -> webdriver.Chrome:
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        if headless:
            options.add_argument("--headless=new")

        from webdriver_manager.chrome import ChromeDriverManager
        install_path = ChromeDriverManager().install()
        
        # Workaround for webdriver-manager bug where it resolves to
        # 'THIRD_PARTY_NOTICES.chromedriver' or 'LICENSE.chromedriver' instead of 'chromedriver'
        if install_path.endswith(".chromedriver"):
            install_path = os.path.join(os.path.dirname(install_path), "chromedriver")
            
        # Ensure it is executable (WDM might have only chmod'd the wrong file)
        if not os.access(install_path, os.X_OK):
            os.chmod(install_path, 0o755)

        service = ChromeService(executable_path=install_path)
        return webdriver.Chrome(service=service, options=options)

    @staticmethod
    def _get_firefox_driver(headless: bool) -> webdriver.Firefox:
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        # Selenium Manager handles geckodriver automatically
        try:
            return webdriver.Firefox(options=options)
        except Exception:
            from webdriver_manager.firefox import GeckoDriverManager
            service = FirefoxService(GeckoDriverManager().install())
            return webdriver.Firefox(service=service, options=options)

    @staticmethod
    def _get_edge_driver(headless: bool) -> webdriver.Edge:
        options = EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        # Selenium Manager handles msedgedriver automatically
        try:
            return webdriver.Edge(options=options)
        except Exception:
            from webdriver_manager.microsoft import EdgeChromiumDriverManager
            service = EdgeService(EdgeChromiumDriverManager().install())
            return webdriver.Edge(service=service, options=options)
