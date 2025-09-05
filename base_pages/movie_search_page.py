import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class movie_search_Page:
        search_option = (By.XPATH, "//input[@placeholder='SEARCH']")
        search_result = (By.CSS_SELECTOR, "p.text-blue-500.font-bold")

        def __init__(self, driver, timeout=10):
            self.driver = driver
            self.wait = WebDriverWait(driver, timeout)

        def search_movie(self, movie_name: str):
            """Search a movie, clear field, and keep it ready for next search."""
            search_box = self.wait.until(EC.element_to_be_clickable(self.search_option))

            # Clear before entering (handles second search automatically)
            search_box.clear()
            search_box.click()
            search_box.send_keys(movie_name)

        def get_first_result(self) -> str:
            """Return the first movie result text."""
            result = self.wait.until(EC.visibility_of_element_located(self.search_result))
            return result.text.strip()

