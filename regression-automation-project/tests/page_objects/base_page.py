from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from tests.utils.browser_config import WaitUtils, BrowserActions
import time


class BasePage:
    """Clase base corregida para todos los Page Objects"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait_utils = WaitUtils(driver)
        self.browser_actions = BrowserActions(driver)
    
    def find_element(self, locator, timeout=20):
        """Encuentra un elemento con espera explícita"""
        return self.wait_utils.wait_for_element_visible(locator, timeout)
    
    def click_element(self, locator, timeout=20):
        """Hace click en un elemento con espera"""
        element = self.wait_utils.wait_for_element_clickable(locator, timeout)
        element.click()
    
    def type_text(self, locator, text, clear_first=True):
        """Escribe texto en un campo"""
        element = self.find_element(locator)
        
        if clear_first:
            element.clear()
            
        element.send_keys(text)
    
    def get_text(self, locator):
        """Obtiene el texto de un elemento"""
        element = self.find_element(locator)
        return element.text
    
    def is_element_visible(self, locator, timeout=10):
        """Verifica si un elemento es visible"""
        return self.browser_actions.is_element_visible(locator, timeout)
    
    def wait_for_page_load(self, timeout=30):
        """Espera a que la página termine de cargar"""
        self.wait_utils.wait_for_page_load(timeout)
    
    def take_screenshot(self, name):
        """Toma screenshot con nombre descriptivo"""
        return self.browser_actions.take_screenshot(name)
    
    def scroll_to_element(self, locator):
        """Desplaza la vista hasta un elemento"""
        self.browser_actions.scroll_to_element(locator)
    
    def safe_click(self, locator, max_retries=3):
        """Click seguro con reintentos"""
        return self.browser_actions.safe_click(locator, max_retries)
    
    def safe_type(self, locator, text, clear_first=True):
        """Escribe texto de forma segura"""
        self.browser_actions.safe_type(locator, text, clear_first)
