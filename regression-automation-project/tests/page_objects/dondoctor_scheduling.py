from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from .base_page import BasePage
from tests.config.dondoctor_config import DondoctorConfig
import time


class DondoctorSchedulingPage(BasePage):
    """Page Object corregido para el agendamiento de citas en dondoctor"""
    
    # Locators del agendamiento
    NUEVA_CITA_BUTTON = (By.XPATH, '//*[@id="new-appointment"]')
    
    # Selectores de aseguradora y plan
    INSURER_DROPDOWN = (By.XPATH, '//*[@id="text-insurers"]')
    INSURER_OPTION = (By.XPATH, '//*[@id="dropdown-insurers"]/ul/li[6]')  # AseguradoraQA
    PLAN_OPTION = (By.XPATH, '//*[@id="dropdown-plans"]/ul/li[3]')  # Plan QA 002
    
    # Búsqueda de servicio
    SERVICE_SEARCH_INPUT = (By.XPATH, '//*[@id="search-input"]')
    SERVICE_OPTION = (By.XPATH, '//*[@id="search-service-dropdown"]/ul/li/ul/li')  # Primer resultado
    SPECIALTY_OPTION = (By.XPATH, '//*[@id="search-service-dropdown"]/ul/li/ul/li[1]')  # Especialidad BOT
    SEARCH_BUTTON = (By.XPATH, '//*[@id="search-button"]')
    
    # Calendario y horarios
    CALENDAR_SECTION = (By.XPATH, '/html/body/div/div[2]/main/section[3]/div/div/div/div[2]/div')
    NEXT_MONTH_BUTTON = (By.XPATH, '//*[@id="next-month"]/i')
    SPECIFIC_DATE_BUTTON = (By.XPATH, '//*[@id="main-scheduling"]/section[3]/div/div/div/div[2]/div/div[7]/button[4]')  # 29-10-2025
    TIME_SLOTS_SECTION = (By.XPATH, '//*[@id="main-scheduling"]/section[3]/div/div/div/div[3]/div')
    SPECIFIC_TIME_BUTTON = (By.XPATH, '//*[@id="main-scheduling"]/section[3]/div/div/div/div[3]/div/div/button[11]')  # 10:00 am
    SUBMIT_BUTTON = (By.XPATH, '//*[@id="submit"]')
    
    # Confirmación
    AUTHORIZATION_INPUT = (By.XPATH, '//*[@id="authorizationNumber"]')
    SKIP_LAW_BUTTON = (By.XPATH, '//*[@id="skip-law-date"]')  # Botón "No"
    SUBMIT_CONFIRM_BUTTON = (By.XPATH, '//*[@id="submit-confirm"]')
    
    # Términos y condiciones
    CONFIRM_READ_CHECKBOX = (By.XPATH, '//*[@id="readed-input"]')
    ACCEPT_TERMS_CHECKBOX = (By.XPATH, '/html/body/div[2]/div/div/div[1]/div/div/div/div[5]/label[1]/input')
    FINAL_SUBMIT_BUTTON = (By.XPATH, '//*[@id="submit"]')  # En el modal
    LISTO_BUTTON = (By.XPATH, '//*[@id="summary-done"]')
    
    # Verificación
    APPOINTMENT_CONTAINER = (By.XPATH, '//*[@id="next-appointments"]/section[1]/div/div/div[3]')
    
    def __init__(self, driver):
        super().__init__(driver)  # Esto es CRÍTICO - llama al constructor de BasePage
    
    def navigate_to_profile(self):
        """Navega al perfil del paciente"""
        self.driver.get(DondoctorConfig.PROFILE_URL)
        self.wait_for_page_load()
    
    def click_nueva_cita(self):
        """Hace click en el botón Nueva Cita"""
        self.safe_click(self.NUEVA_CITA_BUTTON)
        time.sleep(2)  # Espera para la redirección
    
    def select_insurer_and_plan(self):
        """Selecciona aseguradora y plan"""
        try:
            # Click en dropdown de aseguradora
            self.safe_click(self.INSURER_DROPDOWN)
            time.sleep(1)
            
            # Seleccionar AseguradoraQA
            self.safe_click(self.INSURER_OPTION)
            time.sleep(1)
            
            # Seleccionar Plan QA 002 (aparece después de seleccionar aseguradora)
            self.safe_click(self.PLAN_OPTION)
            time.sleep(1)
            return True
        except Exception as e:
            print(f"Error seleccionando aseguradora/plan: {e}")
            self.take_screenshot("insurer_selection_error")
            return False
    
    def search_and_select_service(self, service_code):
        """Busca y selecciona el servicio"""
        try:
            # Escribir código del servicio
            self.safe_type(self.SERVICE_SEARCH_INPUT, service_code)
            time.sleep(2)  # Esperar que carguen resultados
            
            # Seleccionar el servicio que aparece
            self.safe_click(self.SERVICE_OPTION)
            time.sleep(1)
            
            # Seleccionar la especialidad
            self.safe_click(self.SPECIALTY_OPTION)
            time.sleep(1)
            return True
        except Exception as e:
            print(f"Error seleccionando servicio: {e}")
            self.take_screenshot("service_selection_error")
            return False
    
    def click_search_button(self):
        """Hace click en el botón Buscar"""
        self.safe_click(self.SEARCH_BUTTON)
        self.wait_utils.wait_for_url_contains("agendamiento")
    
    def select_date_and_time(self):
        """Selecciona fecha y hora en el calendario"""
        try:
            # Scroll hasta el calendario
            self.scroll_to_element(self.CALENDAR_SECTION)
            time.sleep(1)
            
            # Seleccionar fecha específica (29-10-2025)
            self.safe_click(self.SPECIFIC_DATE_BUTTON)
            time.sleep(1)
            
            # Seleccionar hora específica (10:00 am)
            self.safe_click(self.SPECIFIC_TIME_BUTTON)
            time.sleep(1)
            
            # Click en Siguiente
            self.safe_click(self.SUBMIT_BUTTON)
            self.wait_utils.wait_for_url_contains("confirmacion")
            return True
        except Exception as e:
            print(f"Error seleccionando fecha/hora: {e}")
            self.take_screenshot("date_time_selection_error")
            return False
    
    def fill_confirmation_details(self, authorization_number):
        """Completa los detalles de confirmación"""
        try:
            # Ingresar número de autorización
            self.safe_type(self.AUTHORIZATION_INPUT, authorization_number)
            
            # Click en "No" para skip law
            self.safe_click(self.SKIP_LAW_BUTTON)
            time.sleep(1)
            
            # Click en Siguiente
            self.safe_click(self.SUBMIT_CONFIRM_BUTTON)
            time.sleep(2)  # Esperar que aparezca el modal
            return True
        except Exception as e:
            print(f"Error en confirmación: {e}")
            self.take_screenshot("confirmation_error")
            return False
    
    def accept_terms_and_finalize(self):
        """Acepta términos y finaliza el agendamiento"""
        try:
            # Marcar checkboxes en el modal
            self.safe_click(self.CONFIRM_READ_CHECKBOX)
            self.safe_click(self.ACCEPT_TERMS_CHECKBOX)
            time.sleep(1)
            
            # Click en Finalizar
            self.safe_click(self.FINAL_SUBMIT_BUTTON)
            self.wait_utils.wait_for_url_contains("resumen")
            
            # Click en Listo
            self.safe_click(self.LISTO_BUTTON)
            self.wait_utils.wait_for_url_contains("perfil")
            return True
        except Exception as e:
            print(f"Error aceptando términos: {e}")
            self.take_screenshot("terms_acceptance_error")
            return False
    
    def is_appointment_scheduled(self):
        """Verifica si la cita fue agendada exitosamente"""
        return self.is_element_visible(self.APPOINTMENT_CONTAINER, timeout=10)
    
    def schedule_complete_appointment(self, appointment_data):
        """Flujo completo de agendamiento con manejo de errores"""
        try:
            # Ir al perfil y empezar agendamiento
            self.navigate_to_profile()
            self.click_nueva_cita()
            
            # Seleccionar aseguradora y plan
            if not self.select_insurer_and_plan():
                return False
            
            # Buscar y seleccionar servicio
            if not self.search_and_select_service(appointment_data["service_code"]):
                return False
            
            self.click_search_button()
            
            # Seleccionar fecha y hora
            if not self.select_date_and_time():
                return False
            
            # Completar confirmación
            if not self.fill_confirmation_details(appointment_data["authorization_number"]):
                return False
            
            # Aceptar términos y finalizar
            if not self.accept_terms_and_finalize():
                return False
            
            return self.is_appointment_scheduled()
            
        except Exception as e:
            print(f"Error en flujo completo de agendamiento: {e}")
            self.take_screenshot("complete_scheduling_error")
            return False
