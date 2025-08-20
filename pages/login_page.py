from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from config.config import BASE_URL

class LoginPage(BasePage):
    USERNAME_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON   = (By.XPATH, "//button[contains(text(),'Acessar')]")
    ERROR_MESSAGE  = (By.ID, "modalText")

    def open_login(self):
        self.open(BASE_URL)

    def login(self, username, password):
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self, timeout=5):
        element = WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        )
        return element.text
