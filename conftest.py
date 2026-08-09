import pytest
from selenium import webdriver

@pytest.fixture(params=['chrome','firefox'])#['chrome','firefox','edge']
def setup_and_teardown(request):
    parameter = request.param

    if parameter == 'chrome':
        driver = webdriver.Chrome()
    elif parameter == 'firefox':
        driver = webdriver.Firefox()
    # elif parameter == 'edge':
    #     driver = webdriver.Edge()

    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()