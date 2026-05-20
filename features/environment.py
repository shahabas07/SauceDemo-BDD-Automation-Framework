"""
Behave Environment — browser setup/teardown and hooks shared across all features.
"""

import os
from datetime import datetime

from utils.driver_factory import DriverFactory
from utils.config import Config
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def before_all(context):
    """Global setup: ensure report/screenshot directories exist."""
    os.makedirs(Config.REPORT_DIR, exist_ok=True)
    os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)


def before_scenario(context, scenario):
    """Create a new WebDriver instance before each scenario."""
    context.driver = DriverFactory.get_driver()
    context.login_page = LoginPage(context.driver)
    context.inventory_page = InventoryPage(context.driver)


def after_scenario(context, scenario):
    """Take a screenshot on failure, then quit the driver."""
    if scenario.status == "failed":
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = scenario.name.replace(" ", "_")[:60]
        screenshot_path = os.path.join(
            Config.SCREENSHOT_DIR,
            f"FAILED_{safe_name}_{timestamp}.png"
        )
        try:
            context.driver.save_screenshot(screenshot_path)
            print(f"\n📸 Screenshot saved: {screenshot_path}")
        except Exception as e:
            print(f"\n⚠️  Could not take screenshot: {e}")

    if hasattr(context, "driver") and context.driver:
        context.driver.quit()


def before_feature(context, feature):
    print(f"\n▶ Feature: {feature.name}")


def after_feature(context, feature):
    print(f"✅ Feature done: {feature.name}")
