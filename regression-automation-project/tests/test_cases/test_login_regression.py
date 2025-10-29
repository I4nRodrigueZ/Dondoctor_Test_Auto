import pytest
import allure
from tests.page_objects.login_page import LoginPage
from tests.utils.test_base import TestBase


@allure.epic("Regression Tests")
@allure.feature("Login Functionality")
class TestLoginRegression(TestBase):
    """Suite de pruebas de regresión para funcionalidad de login"""
    
    @pytest.fixture
    def login_page(self):
        """Fixture que retorna una instancia de LoginPage"""
        return LoginPage(self.driver)
    
    @allure.story("Login Exitoso")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    @pytest.mark.smoke
    @pytest.mark.login
    def test_successful_login(self, login_page):
        """
        Test Case: Login exitoso con credenciales válidas
        """
        with allure.step("Navegar a la página de login"):
            login_page.navigate_to_login("https://example.com/login")
        
        with allure.step("Ingresar credenciales válidas"):
            login_page.login("usuario_valido", "contraseña_valida")
        
        with allure.step("Verificar login exitoso"):
            assert login_page.is_login_successful(), "El login debería ser exitoso"
            assert "Bienvenido" in login_page.get_success_message()
    
    @allure.story("Login Fallido")
    @allure.severity(allure.severity_level.HIGH)
    @pytest.mark.regression
    @pytest.mark.login
    def test_failed_login_invalid_credentials(self, login_page):
        """
        Test Case: Login fallido con credenciales inválidas
        """
        with allure.step("Navegar a la página de login"):
            login_page.navigate_to_login("https://example.com/login")
        
        with allure.step("Ingresar credenciales inválidas"):
            login_page.login("usuario_invalido", "contraseña_invalida")
        
        with allure.step("Verificar mensaje de error"):
            error_message = login_page.get_error_message()
            assert "credenciales inválidas" in error_message.lower()
    
    @allure.story("Campos Obligatorios")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_required_fields_validation(self, login_page):
        """
        Test Case: Validación de campos obligatorios
        """
        with allure.step("Navegar a la página de login"):
            login_page.navigate_to_login("https://example.com/login")
        
        with allure.step("Dejar campos vacíos y intentar login"):
            login_page.login("", "")
        
        with allure.step("Verificar validación de campos"):
            # Aquí puedes agregar verificaciones específicas de validación
            assert login_page.is_element_visible(login_page.ERROR_MESSAGE)