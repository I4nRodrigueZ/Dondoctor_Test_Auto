from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    """Page Object para la página de login"""
    
    # Locators
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password") 
    LOGIN_BUTTON = (By.ID, "login-btn")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "welcome-message")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
    
    def navigate_to_login(self, url):
        """Navega a la página de login"""
        self.driver.get(url)
    
    def login(self, username, password):
        """Realiza el proceso de login"""
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)
    
    def get_error_message(self):
        """Obtiene el mensaje de error"""
        return self.get_text(self.ERROR_MESSAGE)
    
    def get_success_message(self):
        """Obtiene el mensaje de éxito"""
        return self.get_text(self.SUCCESS_MESSAGE)
    
    def is_login_successful(self):
        """Verifica si el login fue exitoso"""
        return self.is_element_visible(self.SUCCESS_MESSAGE)
    