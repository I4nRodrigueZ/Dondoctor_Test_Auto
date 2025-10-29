from selenium.webdriver.common.by import By
from .base_page import BasePage
from tests.config.test_config import TestConfig


class AppointmentSchedulingPage(BasePage):
    """Page Object para el agendamiento de citas médicas"""
    
    # Locators para agendamiento
    SCHEDULE_APPOINTMENT_BUTTON = (By.ID, "schedule-appointment")
    SPECIALTY_DROPDOWN = (By.ID, "specialty")
    DOCTOR_DROPDOWN = (By.ID, "doctor")
    DATE_PICKER = (By.ID, "appointment-date")
    TIME_SLOT = (By.XPATH, "//div[@class='time-slot' and @data-time='{time}']")
    REASON_TEXTAREA = (By.ID, "reason")
    SYMPTOMS_TEXTAREA = (By.ID, "symptoms")
    CONFIRM_BUTTON = (By.ID, "confirm-appointment")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "appointment-success")
    APPOINTMENT_ID = (By.ID, "appointment-id")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def navigate_to_scheduling(self):
        """Navega a la página de agendamiento"""
        self.driver.get(TestConfig.SCHEDULING_URL)
    
    def select_specialty(self, specialty):
        """Selecciona la especialidad médica"""
        self.select_dropdown_by_visible_text(self.SPECIALTY_DROPDOWN, specialty)
    
    def select_doctor(self, doctor_name):
        """Selecciona el doctor"""
        self.select_dropdown_by_visible_text(self.DOCTOR_DROPDOWN, doctor_name)
    
    def select_date(self, date):
        """Selecciona la fecha de la cita"""
        self.type_text(self.DATE_PICKER, date)
    
    def select_time_slot(self, time_slot):
        """Selecciona el horario disponible"""
        time_locator = (self.TIME_SLOT[0], self.TIME_SLOT[1].format(time=time_slot))
        self.click_element(time_locator)
    
    def fill_appointment_details(self, reason, symptoms):
        """Completa los detalles de la cita"""
        self.type_text(self.REASON_TEXTAREA, reason)
        self.type_text(self.SYMPTOMS_TEXTAREA, symptoms)
    
    def schedule_appointment(self, appointment_data):
        """Flujo completo de agendamiento"""
        self.navigate_to_scheduling()
        self.select_specialty(appointment_data["specialty"])
        self.select_doctor(appointment_data["doctor"])
        self.select_date(appointment_data["date"])
        self.select_time_slot(appointment_data["time"])
        self.fill_appointment_details(
            appointment_data["reason"], 
            appointment_data["symptoms"]
        )
        self.click_element(self.CONFIRM_BUTTON)
    
    def get_appointment_id(self):
        """Obtiene el ID de la cita agendada"""
        return self.get_text(self.APPOINTMENT_ID)
    
    def is_appointment_scheduled(self):
        """Verifica si la cita fue agendada exitosamente"""
        return self.is_element_visible(self.SUCCESS_MESSAGE)