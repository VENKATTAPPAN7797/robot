import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class movie_search_Page:


        type_option = (By.XPATH, "(//div[@class=' css-1hwfws3']//div)[1]")
        search_result = (By.CSS_SELECTOR, "p.text-blue-500.font-bold")

        def __init__(self, driver, timeout=10):
            self.driver = driver
            self.wait = WebDriverWait(driver, timeout)

        def choose_type(self):
            type = self.driver.find_element(self.type_option)
            type.click()
            time.sleep(5)
