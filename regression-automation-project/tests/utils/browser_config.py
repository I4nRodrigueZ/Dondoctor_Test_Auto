from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import logging


class BrowserFactory:
    """Factory mejorada para crear y configurar instancias del navegador para dondoctor"""
    
    @staticmethod
    def get_driver(browser_type="chrome", headless=False):
        """
        Retorna una instancia configurada del WebDriver optimizada para dondoctor
        
        Args:
            browser_type: Tipo de navegador ('chrome', 'firefox')
            headless: Si ejecuta en modo sin interfaz gráfica
        
        Returns:
            WebDriver instance optimizado para sistemas médicos
        """
        if browser_type.lower() == "chrome":
            options = Options()
            
            # Configuración para evitar detección como bot (CRÍTICO para sistemas médicos)
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_experimental_option("excludeSwitches", ["enable-automation"])
            options.add_experimental_option('useAutomationExtension', False)
            options.add_argument("--disable-web-security")
            options.add_argument("--allow-running-insecure-content")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-gpu")
            options.add_argument("--window-size=1920,1080")
            
            # Headless configuration
            if headless:
                options.add_argument("--headless=new")  # Nueva sintaxis para Chrome
                
            # Configuraciones adicionales para estabilidad
            options.add_argument("--disable-extensions")
            options.add_argument("--disable-popup-blocking")
            options.add_argument("--ignore-certificate-errors")
            options.add_argument("--disable-notifications")
            
            # Configuración automática del ChromeDriver
            try:
                service = Service(ChromeDriverManager().install())
                driver = webdriver.Chrome(service=service, options=options)
                
                # Ejecutar script para evitar detección
                driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
                
            except Exception as e:
                logging.error(f"Error al inicializar ChromeDriver: {e}")
                raise
            
        else:
            raise ValueError(f"Navegador no soportado: {browser_type}")
        
        # Configuraciones de tiempo de espera optimizadas para dondoctor
        driver.implicitly_wait(15)  # Aumentado para sistemas médicos
        driver.set_page_load_timeout(45)
        
        return driver


class WaitUtils:
    """Utilidades mejoradas para esperas explícitas en dondoctor"""
    
    def __init__(self, driver, timeout=30):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.logger = logging.getLogger(__name__)
    
    def wait_for_element_visible(self, locator, custom_timeout=None):
        """Espera a que un elemento sea visible con timeout personalizado"""
        wait = self.wait if custom_timeout is None else WebDriverWait(self.driver, custom_timeout)
        try:
            return wait.until(EC.visibility_of_element_located(locator))
        except Exception as e:
            self.logger.warning(f"Elemento no visible: {locator} - {e}")
            raise
    
    def wait_for_element_clickable(self, locator, custom_timeout=None):
        """Espera a que un elemento sea clickeable con timeout personalizado"""
        wait = self.wait if custom_timeout is None else WebDriverWait(self.driver, custom_timeout)
        try:
            return wait.until(EC.element_to_be_clickable(locator))
        except Exception as e:
            self.logger.warning(f"Elemento no clickeable: {locator} - {e}")
            raise
    
    def wait_for_page_load(self, timeout=30):
        """Espera a que la página termine de cargar"""
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
        except Exception as e:
            self.logger.warning(f"Página no cargó completamente: {e}")
    
    def wait_for_url_contains(self, text, timeout=20):
        """Espera a que la URL contenga un texto específico"""
        try:
            WebDriverWait(self.driver, timeout).until(EC.url_contains(text))
        except Exception as e:
            self.logger.warning(f"URL no contiene '{text}': {e}")
            raise


class BrowserActions:
    """Acciones avanzadas del navegador para pruebas de dondoctor"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait_utils = WaitUtils(driver)
    
    def is_element_visible(self, locator, timeout=10):
        """Verifica si un elemento es visible"""
        try:
            self.wait_utils.wait_for_element_visible(locator, timeout)
            return True
        except:
            return False
    
    def safe_click(self, locator, max_retries=3):
        """Click seguro con reintentos para elementos inestables"""
        for attempt in range(max_retries):
            try:
                element = self.wait_utils.wait_for_element_clickable(locator)
                element.click()
                return True
            except Exception as e:
                if attempt == max_retries - 1:
                    raise e
                time.sleep(1)  # Espera breve antes de reintentar
        return False
    
    def safe_type(self, locator, text, clear_first=True):
        """Escribe texto de forma segura con validación"""
        element = self.wait_utils.wait_for_element_visible(locator)
        
        if clear_first:
            element.clear()
            
        element.send_keys(text)
        
        # Verificar que el texto se escribió correctamente
        actual_value = element.get_attribute('value')
        if actual_value != text:
            # Reintentar si el texto no se escribió correctamente
            element.clear()
            element.send_keys(text)
    
    def select_dropdown_by_visible_text(self, dropdown_locator, text):
        """Selecciona una opción de dropdown por texto visible"""
        from selenium.webdriver.support.ui import Select
        
        dropdown_element = self.wait_utils.wait_for_element_visible(dropdown_locator)
        select = Select(dropdown_element)
        select.select_by_visible_text(text)
    
    def select_dropdown_by_value(self, dropdown_locator, value):
        """Selecciona una opción de dropdown por valor"""
        from selenium.webdriver.support.ui import Select
        
        dropdown_element = self.wait_utils.wait_for_element_visible(dropdown_locator)
        select = Select(dropdown_element)
        select.select_by_value(value)
    
    def take_screenshot(self, test_name):
        """Toma screenshot con nombre descriptivo"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"tests/reports/screenshots/{test_name}_{timestamp}.png"
        
        # Crear directorio si no existe
        import os
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        self.driver.save_screenshot(filename)
        return filename
    
    def scroll_to_element(self, locator):
        """Desplaza la vista hasta un elemento"""
        element = self.wait_utils.wait_for_element_visible(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    
    def highlight_element(self, locator, duration=2):
        """Resalta un elemento temporalmente (útil para debug)"""
        element = self.wait_utils.wait_for_element_visible(locator)
        original_style = element.get_attribute("style")
        
        # Aplicar estilo de resaltado
        self.driver.execute_script(
            "arguments[0].setAttribute('style', arguments[1]);",
            element,
            "border: 3px solid red; background-color: yellow;"
        )
        
        time.sleep(duration)
        
        # Restaurar estilo original
        self.driver.execute_script(
            "arguments[0].setAttribute('style', arguments[1]);",
            element,
            original_style
        )
