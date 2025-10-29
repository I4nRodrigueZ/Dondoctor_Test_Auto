import pytest
import allure
import logging
from selenium import webdriver
from .browser_config import BrowserFactory, WaitUtils, BrowserActions


class TestBase:
    """Clase base mejorada para todas las pruebas de regresión de dondoctor"""
    
    @pytest.fixture(autouse=True)
    def setup(self, request):
        """Fixture que se ejecuta antes de cada test con mejoras para dondoctor"""
        # Configurar logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(request.node.name)
        
        # Obtener configuración del test
        self.headless = not request.config.getoption("--headed")
        self.browser_type = request.config.getoption("--browser")
        
        # Inicializar driver y utilitarios
        self.driver = BrowserFactory.get_driver(
            browser_type=self.browser_type, 
            headless=self.headless
        )
        self.wait_utils = WaitUtils(self.driver)
        self.browser_actions = BrowserActions(self.driver)
        
        # Hacer disponibles en el test class
        request.cls.driver = self.driver
        request.cls.wait_utils = self.wait_utils
        request.cls.browser_actions = self.browser_actions
        request.cls.logger = self.logger
        
        # Configurar Allure
        request.cls.allure = allure
        
        self.logger.info(f"Test configurado - Browser: {self.browser_type}, Headless: {self.headless}")
        
        yield
        
        # Cleanup después de cada test
        self.teardown(request)
    
    def teardown(self, request):
        """Limpieza mejorada después de cada test"""
        try:
            # Tomar screenshot si el test falló
            if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
                screenshot_path = self.browser_actions.take_screenshot(f"FAILED_{request.node.name}")
                allure.attach.file(screenshot_path, name="Screenshot on Failure", 
                                 attachment_type=allure.attachment_type.PNG)
                
            # Cerrar browser
            if self.driver:
                self.driver.quit()
                self.logger.info("Browser cerrado exitosamente")
                
        except Exception as e:
            self.logger.error(f"Error durante teardown: {e}")
    
    @pytest.hookimpl(tryfirst=True, hookwrapper=True)
    def pytest_runtest_makereport(self):
        """Hook para obtener el reporte del test"""
        outcome = yield
        rep = outcome.get_result()
        
        # Guardar reporte en el nodo del test
        setattr(self, "rep_" + rep.when, rep)