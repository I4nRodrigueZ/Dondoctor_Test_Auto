class DondoctorConfig:
    """Configuración específica para dondoctor QA"""
    
    # URLs base
    BASE_URL = "https://app-scheduler-qa-testing-001.azurewebsites.net"
    PATIENT_BASE_URL = f"{BASE_URL}/paciente"
    LOGIN_URL = f"{PATIENT_BASE_URL}/ingreso"
    PROFILE_URL = f"{PATIENT_BASE_URL}/perfil"
    SCHEDULING_URL = f"{PATIENT_BASE_URL}/agendamiento"
    CONFIRMATION_URL = f"{PATIENT_BASE_URL}/confirmacion"
    SUMMARY_URL = f"{PATIENT_BASE_URL}/resumen"
    
    # Credenciales de prueba
    TEST_PATIENT = {
        "document_type": "Cédula de Ciudadanía",
        "document_number": "1012567890",
        "password": "Fantastic75"
    }
    
    # Datos para agendamiento
    APPOINTMENT_DATA = {
        "insurer": "AseguradoraQA",
        "plan": "Plan QA 002",
        "service_code": "0200",
        "service_name": "0200",  # El servicio que aparece al buscar
        "specialty": "Especialidad BOT",
        "date": "29-10-2025",  # DD-MM-YYYY
        "time": "10:00 am",
        "authorization_number": "165321",
        "accept_terms": True
    }
    
    # Timeouts específicos para dondoctor
    ELEMENT_TIMEOUT = 20
    PAGE_LOAD_TIMEOUT = 60
    AJAX_TIMEOUT = 15
