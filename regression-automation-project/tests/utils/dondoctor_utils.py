import random
import string
from datetime import datetime, timedelta


class DondoctorTestUtils:
    """Utilidades específicas para pruebas de dondoctor"""
    
    @staticmethod
    def generate_test_email():
        """Genera un email único para pruebas"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        return f"test_{timestamp}@dondoctor.com"
    
    @staticmethod
    def generate_future_date(days_from_today=7):
        """Genera una fecha futura para citas"""
        future_date = datetime.now() + timedelta(days=days_from_today)
        return future_date.strftime("%Y-%m-%d")
    
    @staticmethod
    def get_available_time_slots():
        """Retorna horarios disponibles comunes"""
        return ["09:00", "10:00", "11:00", "14:00", "15:00", "16:00"]
    
    @staticmethod
    def get_specialties():
        """Retorna especialidades médicas disponibles"""
        return [
            "Cardiología",
            "Dermatología", 
            "Pediatría",
            "Ginecología",
            "Ortopedia",
            "Neurología"
        ]