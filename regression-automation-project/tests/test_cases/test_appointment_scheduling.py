import pytest
import allure
from tests.page_objects.dondoctor_login import DondoctorLoginPage
from tests.page_objects.appointment_scheduling import AppointmentSchedulingPage
from tests.utils.test_base import TestBase
from tests.config.test_config import TestConfig


@allure.epic("dondoctor Regression Tests")
@allure.feature("Appointment Scheduling")
class TestAppointmentScheduling(TestBase):
    """Pruebas de regresión para agendamiento de citas"""
    
    @pytest.fixture
    def login_page(self):
        return DondoctorLoginPage(self.driver)
    
    @pytest.fixture
    def scheduling_page(self):
        return AppointmentSchedulingPage(self.driver)
    
    @allure.story("Agendamiento exitoso de cita médica")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    @pytest.mark.smoke
    def test_successful_appointment_scheduling(self, login_page, scheduling_page):
        """
        Test Case: Agendamiento exitoso de una cita médica
        """
        with allure.step("Login como paciente"):
            login_page.login(
                TestConfig.TEST_PATIENT["email"],
                TestConfig.TEST_PATIENT["password"],
                role="patient"
            )
            assert login_page.is_login_successful(), "Login debería ser exitoso"
        
        with allure.step("Agendar nueva cita médica"):
            scheduling_page.schedule_appointment(TestConfig.APPOINTMENT_DATA)
            
        with allure.step("Verificar que la cita fue agendada"):
            assert scheduling_page.is_appointment_scheduled(), "La cita debería agendarse exitosamente"
            
            appointment_id = scheduling_page.get_appointment_id()
            assert appointment_id, "Debería generarse un ID de cita"
            
            allure.attach(f"Appointment ID: {appointment_id}", "ID de cita generado")
    
    @allure.story("Validación de campos obligatorios en agendamiento")
    @allure.severity(allure.severity_level.HIGH)
    @pytest.mark.regression
    def test_required_fields_validation(self, login_page, scheduling_page):
        """
        Test Case: Validar que los campos obligatorios son requeridos
        """
        with allure.step("Login como paciente"):
            login_page.login(
                TestConfig.TEST_PATIENT["email"],
                TestConfig.TEST_PATIENT["password"]
            )
        
        with allure.step("Intentar agendar sin completar campos obligatorios"):
            scheduling_page.navigate_to_scheduling()
            scheduling_page.click_element(scheduling_page.CONFIRM_BUTTON)
            
        with allure.step("Verificar mensajes de validación"):
            # Aquí necesitamos ver los mensajes de error específicos
            # Esto depende de la implementación de dondoctor
            assert scheduling_page.is_element_visible((By.CLASS_NAME, "error-message"))