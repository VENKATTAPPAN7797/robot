import time


from base_pages.movie_search_page import movie_search_Page
from utilities import excel_utils_movie
from utilities.read_properties import Read_config
from utilities.custom_logger import Log_Maker


class Test_02_Movie_selection:
    discover_home_page = Read_config.discover_home_page()
    logger = Log_Maker.log_gen()

    # Test data
    path = ".//test_data//movie_select.xlsx"

    def test_movie_selection(self, setup):
        self.logger.info("*******************Test_02_Movie_selection_Started*********************")
        self.driver = setup
        time.sleep(5)
        self.driver.get(self.discover_home_page)
        time.sleep(5)
        self.driver.maximize_window()
        time.sleep(5)
        self.logger.info("*************Home page opened**************")

        # Object creation of job page
        self.select_movie_new = movie_search_Page(self.driver)

        self.rows = excel_utils_movie.get_row_count2(self.path, "movie")
        print("num of rows", self.rows)

        self.rows = excel_utils_movie.get_row_count2(self.path, "movie")
        self.logger.info(f"Excel Row Count: {self.rows}")  # Log row count

        if self.rows is None:
            self.logger.error("Failed to fetch row count. Check Excel file path or sheet name.")
            assert False, "Excel row count is None. Stopping test."

        if self.rows < 2:
            self.logger.error("No data available in the Excel file for case creation.")
            assert False, "No valid data available in Excel sheet."

        for r in range(2, self.rows +2):  # Corrected loop range
            self.movie_name = excel_utils_movie.read_data2(self.path, "movie", r, 1)


            if not self.movie_name :
                self.logger.error(f"Row {r} - category_name  is empty. Skipping row.")
                continue

            self.select_movie_new.search_movie(self.movie_name)
            self.logger.info("******Movie search done******")

            result_text = self.select_movie_new.get_first_result()
            self.logger.info(f"****** Found result: {result_text} ******")

            # Assertion happens here
            assert self.movie_name.lower() in result_text.lower(), \
                f"Expected '{self.movie_name}' but got '{result_text}'"

