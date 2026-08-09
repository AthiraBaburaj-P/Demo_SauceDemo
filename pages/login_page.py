from selenium.webdriver.common.by import By
from PART_C.Demo_Saucedemo_Framework.pages.base_page import BasePage
from time import sleep

class LoginPage(BasePage):

    username = (By.ID,'user-name')
    password = (By.ID,'password')
    login_button = (By.ID,'login-button')

    def enter_username(self,username):
        self.enter_text(self.username,username)
        # sleep(3)

    def enter_password(self,password):
        self.enter_text(self.password,password)
        # sleep(3)

    def click_login_button(self):
        self.click(self.login_button)


