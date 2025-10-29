from selenium.webdriver.common.by import By
from .base_page import BasePage
from tests.config.test_config import TestConfig


class AppointmentManagementPage(BasePage):
    """Page Object para cancelación y reprogramación de citas"""
    
    # Locators para gestión
    MY_APPOINTMENTS_BUTTON = (By.ID, "my-appointments")
    APPOINTMENT_ITEM = (By.XPATH, "//div[@class='appointment-item']")
    CANCEL_BUTTON = (By.XPATH, ".//button[contains(text(), 'Cancelar')]")
    RESCHEDULE_BUTTON = (By.XPATH, ".//button[contains(text(), 'Reprogramar')]")
    CONFIRM_CANCEL_BUTTON = (By.ID, "confirm-cancel")
    CONFIRM_RESCHEDULE_BUTTON = (By.ID, "confirm-reschedule")
    CANCEL_REASON_TEXTAREA = (By.ID, "cancel-reason")
    NEW_DATE_PICKER = (By.ID, "new-appointment-date")
    NEW_TIME_SLOT = (By.XPATH, "//div[@class='time-slot available']")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def navigate_to_my_appointments(self):
        """Navega a mis citas"""
        self.driver.get(TestConfig.APPOINTMENTS_URL)
    
    def get_appointment_by_id(self, appointment_id):
        """Encuentra una cita por su ID"""
        appointment_locator = (
            By.XPATH, 
            f"//div[@class='appointment-item' and contains(., '{appointment_id}')]"
        )
        return self.find_element(appointment_locator)
    
    def cancel_appointment(self, appointment_id, reason="Prueba automatizada"):
        """Cancela una cita específica"""
        self.navigate_to_my_appointments()
        appointment_element = self.get_appointment_by_id(appointment_id)
        
        # Hacer click en cancelar dentro del elemento de la cita
        cancel_btn = appointment_element.find_element(*self.CANCEL_BUTTON)
        cancel_btn.click()
        
        # Completar razón de cancelación y confirmar
        self.type_text(self.CANCEL_REASON_TEXTAREA, reason)
        self.click_element(self.CONFIRM_CANCEL_BUTTON)
    
    def reschedule_appointment(self, appointment_id, new_date, new_time):
        """Reprograma una cita específica"""
        self.navigate_to_my_appointments()
        appointment_element = self.get_appointment_by_id(appointment_id)
        
        # Hacer click en reprogramar
        reschedule_btn = appointment_element.find_element(*self.RESCHEDULE_BUTTON)
        reschedule_btn.click()
        
        # Seleccionar nueva fecha y hora
        self.type_text(self.NEW_DATE_PICKER, new_date)
        
        # Seleccionar nuevo horario disponible
        new_time_locator = (self.NEW_TIME_SLOT[0], self.NEW_TIME_SLOT[1] + f"[@data-time='{new_time}']")
        self.click_element(new_time_locator)
        
        self.click_element(self.CONFIRM_RESCHEDULE_BUTTON)
    
    def is_appointment_cancelled(self, appointment_id):
        """Verifica si una cita fue cancelada"""
        appointment_element = self.get_appointment_by_id(appointment_id)
        return "cancelada" in appointment_element.text.lower()
    
    def is_appointment_rescheduled(self, appointment_id, new_date):
        """Verifica si una cita fue reprogramada"""
        appointment_element = self.get_appointment_by_id(appointment_id)
        return new_date in appointment_element.text