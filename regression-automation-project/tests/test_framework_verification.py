import pytest
from selenium.webdriver.common.by import By
from tests.utils.test_base import TestBase


class TestFrameworkVerification(TestBase):
    """Prueba para verificar que el framework funciona correctamente"""
    
    def test_browser_initialization(self):
        """Verifica que el browser se inicializa correctamente"""
        assert self.driver is not None
        assert self.wait_utils is not None
        assert self.browser_actions is not None
        self.logger.info("✅ Browser inicializado correctamente")
        
    def test_navigation(self):
        """Verifica la navegación básica"""
        self.driver.get("https://www.google.com")
        assert "Google" in self.driver.title
        self.logger.info("✅ Navegación a Google exitosa")
        
    def test_element_interaction(self):
        """Verifica la interacción con elementos"""
        self.driver.get("https://www.google.com")
        search_box = (By.NAME, "q")
        assert self.browser_actions.is_element_visible(search_box)
        self.logger.info("✅ Elemento de búsqueda visible")
        
    def test_screenshot_capability(self):
        """Verifica la capacidad de tomar screenshots"""
        self.driver.get("https://www.google.com")
        screenshot_path = self.browser_actions.take_screenshot("google_test")
        assert screenshot_path is not None
        self.logger.info(f"✅ Screenshot tomado: {screenshot_path}")
