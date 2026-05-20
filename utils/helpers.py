"""
Reusable helper utilities for the automation framework.
"""

import os
import time
from datetime import datetime

from selenium.webdriver.remote.webdriver import WebDriver

from utils.config import Config


def take_screenshot(driver: WebDriver, test_name: str) -> str:
    """
    Captures a screenshot and saves it to the screenshots directory.

    Args:
        driver: Active WebDriver instance
        test_name: Descriptive name used in the filename

    Returns:
        Full path to the saved screenshot
    """
    os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = test_name.replace(" ", "_").replace("/", "_")
    filename = f"{safe_name}_{timestamp}.png"
    filepath = os.path.join(Config.SCREENSHOT_DIR, filename)
    driver.save_screenshot(filepath)
    return filepath


def get_timestamp() -> str:
    """Returns a formatted timestamp string: YYYYMMDD_HHMMSS."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def sort_prices_ascending(prices: list[float]) -> list[float]:
    """Returns a new list with prices sorted from low to high."""
    return sorted(prices)


def sort_prices_descending(prices: list[float]) -> list[float]:
    """Returns a new list with prices sorted from high to low."""
    return sorted(prices, reverse=True)
