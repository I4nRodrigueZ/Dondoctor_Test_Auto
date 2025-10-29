import pytest
import allure
from tests.page_objects.dondoctor_login import DondoctorLoginPage
from tests.page_objects.appointment_management import AppointmentManagementPage
from tests.page_objects.appointment_scheduling import AppointmentSchedulingPage
from tests.utils.test_base import TestBase
from tests.config.test_config import TestConfig


@allure.epic("dondoctor Regression Tests")  
@allure.feature("Appointment Management")
class TestAppointmentManagement(TestBase):
    """Pruebas de regresión para gestión de citas"""
    
    @pytest.fixture
    def login_page(self):
        return DondoctorLoginPage(self.driver)
    
    @pytest.fixture
    def scheduling_page(self):
        return AppointmentSchedulingPage(self.driver)
    
    @pytest.fixture
    def management_page(self):
        return AppointmentManagementPage(self.driver)
    
    @allure.story("Cancelación exitosa de cita")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    def test_appointment_cancellation(self, login_page, scheduling_page, management_page):
        """
        Test Case: Cancelación exitosa de una cita médica
        """
        appointment_id = None
        
        with allure.step("Login y agendar cita de prueba"):
            login_page.login(
                TestConfig.TEST_PATIENT["email"],
                TestConfig.TEST_PATIENT["password"]
            )
            scheduling_page.schedule_appointment(TestConfig.APPOINTMENT_DATA)
            appointment_id = scheduling_page.get_appointment_id()
        
        with allure.step("Cancelar la cita recién agendada"):
            management_page.cancel_appointment(appointment_id, "Cambio de planes")
            
        with allure.step("Verificar que la cita fue cancelada"):
            assert management_page.is_appointment_cancelled(appointment_id), "La cita debería aparecer como cancelada"
    
    @allure.story("Reprogramación exitosa de cita")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression  
    def test_appointment_rescheduling(self, login_page, scheduling_page, management_page):
        """
        Test Case: Reprogramación exitosa de una cita médica
        """
        appointment_id = None
        new_date = "2024-12-20"
        new_time = "14:00"
        
        with allure.step("Login y agendar cita de prueba"):
            login_page.login(
                TestConfig.TEST_PATIENT["email"], 
                TestConfig.TEST_PATIENT["password"]
            )
            scheduling_page.schedule_appointment(TestConfig.APPOINTMENT_DATA)
            appointment_id = scheduling_page.get_appointment_id()
        
        with allure.step("Reprogramar la cita"):
            management_page.reschedule_appointment(appointment_id, new_date, new_time)
            
        with allure.step("Verificar reprogramación exitosa"):
            assert management_page.is_appointment_rescheduled(appointment_id, new_date), "La cita debería mostrar la nueva fecha"