import pytest

from PART_C.Demo_Saucedemo_Framework.pages.login_page import LoginPage
from PART_C.Demo_Saucedemo_Framework.utilities import read_excel

@pytest.mark.parametrize("username,password", read_excel.get_data())
def test_invalid_login(setup_and_teardown,username,password):
    lp = LoginPage(setup_and_teardown)
    lp.enter_username(username)
    lp.enter_password(password)
    lp.click_login_button()



    # pytest -vs --html=reports/report1.html --self-contained-html 