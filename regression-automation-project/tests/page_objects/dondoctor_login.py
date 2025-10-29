from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from .base_page import BasePage
from tests.config.dondoctor_config import DondoctorConfig
import time


class DondoctorLoginPage(BasePage):
    """Page Object corregido para el login de dondoctor"""
    
    # Locators del login
    ENTRAR_BUTTON = (By.XPATH, '//*[@id="responsive-menu"]/div[2]/ul/a[2]')
    DOCUMENT_TYPE_DROPDOWN = (By.XPATH, '//*[@id="documentTypeID"]')
    DOCUMENT_TYPE_OPTION = (By.XPATH, '//*[@id="documentTypeID"]/option[2]')  # Cédula de Ciudadanía
    DOCUMENT_NUMBER_INPUT = (By.XPATH, '//*[@id="documentNumber"]')
    PASSWORD_INPUT = (By.XPATH, '//*[@id="inp-pass"]')
    INGRESAR_BUTTON = (By.XPATH, '//*[@id="submit-login"]')
    CANCELAR_BUTTON = (By.XPATH, '//button[contains(text(), "Cancelar")]')
    
    def __init__(self, driver):
        super().__init__(driver)  # Esto es CRÍTICO - llama al constructor de BasePage
    
    def navigate_to_patient_site(self):
        """Navega al sitio principal del paciente"""
        self.driver.get(DondoctorConfig.PATIENT_BASE_URL)
        self.wait_for_page_load()
    
    def click_entrar_button(self):
        """Hace click en el botón Entrar"""
        self.safe_click(self.ENTRAR_BUTTON)
        self.wait_utils.wait_for_url_contains("ingreso")
    
    def select_document_type(self):
        """Selecciona 'Cédula de Ciudadanía' en el dropdown"""
        # Click para abrir el dropdown
        self.safe_click(self.DOCUMENT_TYPE_DROPDOWN)
        time.sleep(1)
        
        # Seleccionar la opción específica
        self.safe_click(self.DOCUMENT_TYPE_OPTION)
    
    def enter_document_number(self, document_number):
        """Ingresa el número de documento"""
        self.safe_type(self.DOCUMENT_NUMBER_INPUT, document_number)
    
    def enter_password(self, password):
        """Ingresa la contraseña"""
        self.safe_type(self.PASSWORD_INPUT, password)
    
    def click_ingresar_button(self):
        """Hace click en el botón Ingresar"""
        self.safe_click(self.INGRESAR_BUTTON)
        self.wait_utils.wait_for_url_contains("perfil")
    
    def login(self, document_number, password):
        """Flujo completo de login"""
        try:
            self.navigate_to_patient_site()
            self.click_entrar_button()
            self.select_document_type()
            self.enter_document_number(document_number)
            self.enter_password(password)
            self.click_ingresar_button()
            return True
        except Exception as e:
            print(f"Error durante login: {e}")
            self.take_screenshot("login_error")
            return False
    
    def is_login_successful(self):
        """Verifica si el login fue exitoso"""
        return DondoctorConfig.PROFILE_URL in self.driver.current_url
