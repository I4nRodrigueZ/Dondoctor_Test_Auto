import pytest

def pytest_addoption(parser):
    """Agregar opciones personalizadas para pytest"""
    parser.addoption(
        "--headed", 
        action="store_true", 
        default=False, 
        help="Ejecutar con interfaz gráfica (no headless)"
    )
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Navegador a usar: chrome, firefox"
    )

@pytest.fixture
def headed(request):
    """Fixture para modo headed"""
    return request.config.getoption("--headed")

@pytest.fixture
def browser_type(request):
    """Fixture para tipo de navegador"""
    return request.config.getoption("--browser")
