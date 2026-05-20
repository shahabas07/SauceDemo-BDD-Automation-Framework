"""
Configuration module — centralised settings for the automation framework.
"""


class Config:
    BASE_URL: str = "https://www.saucedemo.com"

    # -------------------------------------------------------------------
    # Credentials
    # -------------------------------------------------------------------
    STANDARD_USER: str = "standard_user"
    LOCKED_OUT_USER: str = "locked_out_user"
    PROBLEM_USER: str = "problem_user"
    PERFORMANCE_GLITCH_USER: str = "performance_glitch_user"
    DEFAULT_PASSWORD: str = "secret_sauce"

    # -------------------------------------------------------------------
    # Timeouts (seconds)
    # -------------------------------------------------------------------
    IMPLICIT_WAIT: int = 0       # Keep at 0 — we use EXPLICIT waits only
    EXPLICIT_WAIT: int = 15
    PAGE_LOAD_TIMEOUT: int = 30

    # -------------------------------------------------------------------
    # Browser
    # -------------------------------------------------------------------
    BROWSER: str = "chrome"      # chrome | firefox | edge
    HEADLESS: bool = False

    # -------------------------------------------------------------------
    # Reporting
    # -------------------------------------------------------------------
    REPORT_DIR: str = "reports"
    SCREENSHOT_DIR: str = "reports/screenshots"
