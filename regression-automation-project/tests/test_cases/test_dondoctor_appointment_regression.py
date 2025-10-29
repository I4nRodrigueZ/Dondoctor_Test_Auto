import pytest
import allure
from tests.page_objects.dondoctor_login import DondoctorLoginPage
from tests.page_objects.dondoctor_scheduling import DondoctorSchedulingPage
from tests.utils.test_base import TestBase
from tests.config.dondoctor_config import DondoctorConfig


@allure.epic("dondoctor Regression Tests")
@allure.feature("Complete Appointment Scheduling Flow")
class TestDondoctorAppointmentRegression(TestBase):
    """Pruebas de regresión para el flujo completo de agendamiento en dondoctor"""
    
    @pytest.fixture
    def login_page(self):
        return DondoctorLoginPage(self.driver)
    
    @pytest.fixture
    def scheduling_page(self):
        return DondoctorSchedulingPage(self.driver)
    
    @allure.story("Flujo completo de agendamiento de cita")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    @pytest.mark.smoke
    def test_complete_appointment_scheduling_flow(self, login_page, scheduling_page):
        """
        Test Case: Flujo completo de agendamiento de cita médica en dondoctor
        """
        with allure.step("1. Login del paciente"):
            login_page.login(
                DondoctorConfig.TEST_PATIENT["document_number"],
                DondoctorConfig.TEST_PATIENT["password"]
            )
            assert login_page.is_login_successful(), "El login debería ser exitoso"
            self.logger.info("✅ Login exitoso")
            self.browser_actions.take_screenshot("after_login")
        
        with allure.step("2. Agendamiento completo de cita"):
            is_scheduled = scheduling_page.schedule_complete_appointment(
                DondoctorConfig.APPOINTMENT_DATA
            )
            
            assert is_scheduled, "La cita debería agendarse exitosamente"
            self.logger.info("✅ Cita agendada exitosamente")
            self.browser_actions.take_screenshot("after_scheduling")
        
        with allure.step("3. Verificar cita en el perfil"):
            # Navegar de vuelta al perfil para verificar
            scheduling_page.navigate_to_profile()
            assert scheduling_page.is_appointment_scheduled(), "La cita debería aparecer en el perfil"
            self.logger.info("✅ Cita verificada en el perfil")
    
    @allure.story("Login exitoso con credenciales válidas")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    def test_successful_login(self, login_page):
        """
        Test Case: Login exitoso con credenciales válidas
        """
        with allure.step("Navegar al sitio y hacer login"):
            login_page.login(
                DondoctorConfig.TEST_PATIENT["document_number"],
                DondoctorConfig.TEST_PATIENT["password"]
            )
        
        with allure.step("Verificar redirección al perfil"):
            assert login_page.is_login_successful(), "Debería redirigir al perfil después del login"
            self.logger.info("✅ Login y redirección exitosos")
            self.browser_actions.take_screenshot("successful_login")
