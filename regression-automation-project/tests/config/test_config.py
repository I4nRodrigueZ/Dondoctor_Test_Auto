class TestConfig:
    """Configuración para el entorno de pruebas de dondoctor"""
    
    # URLs base
    BASE_URL = "https://qa.dondoctor.com"  # Asumo la URL del QA environment
    LOGIN_URL = f"{BASE_URL}/login"
    DASHBOARD_URL = f"{BASE_URL}/dashboard"
    SCHEDULING_URL = f"{BASE_URL}/scheduling"
    APPOINTMENTS_URL = f"{BASE_URL}/appointments"
    SETTINGS_URL = f"{BASE_URL}/settings"
    
    # Credenciales de prueba (debes obtenerlas del equipo)
    TEST_DOCTOR = {
        "email": "doctor_test@dondoctor.com",
        "password": "TestPassword123"
    }
    
    TEST_PATIENT = {
        "email": "patient_test@dondoctor.com", 
        "password": "TestPassword123"
    }
    
    TEST_ADMIN = {
        "email": "admin_test@dondoctor.com",
        "password": "TestPassword123"
    }
    
    # Datos de prueba para citas
    APPOINTMENT_DATA = {
        "specialty": "Cardiología",
        "doctor": "Dr. Juan Pérez",
        "date": "2024-12-15",
        "time": "10:00 AM",
        "reason": "Consulta general",
        "symptoms": "Dolor en el pecho"
    }
    
    # Timeouts
    ELEMENT_TIMEOUT = 30
    PAGE_LOAD_TIMEOUT = 60