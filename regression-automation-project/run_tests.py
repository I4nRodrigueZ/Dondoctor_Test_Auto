#!/usr/bin/env python3
"""
Script principal para ejecutar pruebas de regresión
"""

import subprocess
import sys
import argparse


def run_tests(test_type="regression", headless=True):
    """
    Ejecuta las pruebas según el tipo especificado
    
    Args:
        test_type: Tipo de pruebas a ejecutar
        headless: Si ejecutar en modo headless
    """
    
    base_command = [
        "poetry", "run", "pytest",
        "-v",
        "--html=tests/reports/report.html",
        "--self-contained-html",
        "--alluredir=tests/reports/allure-results"
    ]
    
    if headless:
        base_command.append("--headless")
    
    # Filtrar por tipo de test
    if test_type == "regression":
        base_command.extend(["-m", "regression"])
    elif test_type == "smoke":
        base_command.extend(["-m", "smoke"])
    elif test_type == "login":
        base_command.extend(["-m", "login"])
    
    print(f"Ejecutando pruebas de {test_type}...")
    result = subprocess.run(base_command)
    
    return result.returncode


def generate_allure_report():
    """Genera reporte de Allure"""
    print("Generando reporte de Allure...")
    subprocess.run([
        "poetry", "run", "allure", "generate", 
        "tests/reports/allure-results", 
        "-o", "tests/reports/allure-report",
        "--clean"
    ])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ejecutor de pruebas de regresión")
    parser.add_argument("--test-type", choices=["regression", "smoke", "login"], 
                       default="regression", help="Tipo de pruebas a ejecutar")
    parser.add_argument("--headed", action="store_true", 
                       help="Ejecutar con interfaz gráfica")
    
    args = parser.parse_args()
    
    # Ejecutar pruebas
    exit_code = run_tests(
        test_type=args.test_type,
        headless=not args.headed
    )
    
    # Generar reportes
    generate_allure_report()
    
    print(f"\n📊 Reportes generados:")
    print(f"   - HTML: tests/reports/report.html")
    print(f"   - Allure: tests/reports/allure-report/index.html")
    
    sys.exit(exit_code)