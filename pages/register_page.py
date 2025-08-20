from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from config.config import BASE_URL

class RegisterPage(BasePage):
    REGISTER_NAVIGATE_BUTTON = (By.XPATH, "/html/body/div[1]/div/div[2]/div/div[1]/form/div[3]/button[2]")
    REGISTER_CONFIRM_BUTTON = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/button[1]")
    EMAIL_INPUT = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/div[2]/input[1]")
    NAME_INPUT = (By.NAME, "name")
    PASSWORD_INPUT = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/div[4]/div[1]/input[1]")
    CONFIRM_PASSWORD_INPUT = (By.NAME, "passwordConfirmation")
    SUCCESS_MESSAGE  = (By.ID, "modalText")

    def open_register(self):
        self.open(BASE_URL)
        self.click(self.REGISTER_NAVIGATE_BUTTON)
    
    def register(self, username, name, password):
        self.fill(self.EMAIL_INPUT, username)
        self.fill(self.NAME_INPUT, name)
        self.fill(self.PASSWORD_INPUT, password)
        self.fill(self.CONFIRM_PASSWORD_INPUT, password)
        self.click(self.REGISTER_CONFIRM_BUTTON)
    
    def get_success_message(self, timeout=5):
        element = WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(self.SUCCESS_MESSAGE)
        )
        return element.text
