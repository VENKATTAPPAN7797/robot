from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class categories_Page:
    OPTIONS = {
        "Popular": "//a[normalize-space()='Popular']",
        "Trend": "//a[normalize-space()='Trend']",
        "Newest": "//a[normalize-space()='Newest']",
        "Top rated": "//a[normalize-space()='Top rated']",
    }

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click_option(self, option_name: str):
        """Click on a given category option by name."""
        if option_name not in self.OPTIONS:
            raise ValueError(f"Invalid option '{option_name}'. Available: {list(self.OPTIONS.keys())}")

        locator = (By.XPATH, self.OPTIONS[option_name])
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

