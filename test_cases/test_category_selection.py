import time


from base_pages.categories_page import categories_Page
from utilities import excel_utils_category
from utilities.read_properties import Read_config
from utilities.custom_logger import Log_Maker


class Test_01_category_selection:
    discover_home_page = Read_config.discover_home_page()
    logger = Log_Maker.log_gen()

    # Test data
    path = ".//test_data//category_choose.xlsx"
    status_list = []

    def test_category_selection(self, setup):
        self.logger.info("*******************Test_01_category_choose_Started*********************")
        self.driver = setup
        time.sleep(5)
        self.driver.get(self.discover_home_page)
        time.sleep(5)
        self.driver.maximize_window()
        time.sleep(5)
        self.logger.info("*************Home page opened**************")

        # Object creation of job page
        self.category_choose_new = categories_Page(self.driver)

        self.rows = excel_utils_category.get_row_count1(self.path, "category")
        print("num of rows", self.rows)

        self.rows = excel_utils_category.get_row_count1(self.path, "category")
        self.logger.info(f"Excel Row Count: {self.rows}")  # Log row count

        if self.rows is None:
            self.logger.error("Failed to fetch row count. Check Excel file path or sheet name.")
            assert False, "Excel row count is None. Stopping test."

        if self.rows < 2:
            self.logger.error("No data available in the Excel file for case creation.")
            assert False, "No valid data available in Excel sheet."

        for r in range(2, self.rows +2):  # Corrected loop range
            self.category_name = excel_utils_category.read_data1(self.path, "category", r, 1)


            if not self.category_name :
                self.logger.error(f"Row {r} - category_name  is empty. Skipping row.")
                continue

            self.category_choose_new.click_option(self.category_name)
            self.logger.info("******Category choose done******")

            if "Fail" in self.status_list:
                self.logger.info("Category selection test is failed")
                assert False
            else:
                self.logger.info("Category selection test is passed")
                assert True