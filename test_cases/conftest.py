from pytest_metadata.plugin import metadata_key
from selenium.webdriver.edge.service import Service
import pytest
from selenium import webdriver


service = Service(executable_path="D:/PYTHON/tmdb_discover/msedgedriver.exe")
options = webdriver.EdgeOptions()
options.add_experimental_option("detach",True)
driver = webdriver.Edge(service=service, options=options)


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="edge", help="Browser to run tests on")

@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")

@pytest.fixture()
def setup(browser):
    global driver
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    elif browser == "edge":
        driver = webdriver.Edge(service=service, options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    return driver
    #driver.quit()

def pytest_configure(config):
    config.stash[metadata_key]['Project Name'] = 'venkat pytest'
    config.stash[metadata_key]['Test Module Name'] = 'Discover Login'
    config.stash[metadata_key]['Tester Name'] = 'Venkattappan'

# Hook for Deleting/Modifying environment info in the HTML report
@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop('Python Home', None)
    metadata.pop('Plugins', None)