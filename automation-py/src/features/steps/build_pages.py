from behave import given, when, then
from pages.buy_pages import BuyPages
from automation_py.Models.dataLogin import get_datos_por_id

@given("que abro la página")
def step_open_page(context):
    context.page = BuyPages(context.driver, context.base_url)
    context.page.open()
    
@when("inicio sesión con el usuario y busco un articulo")
def step_logIn_and_search_articule(context):
    datos = get_datos_por_id(1)
    context.page.stepsTestBuy(
        first_name = datos["First_name"],
        lastName = datos["Last_name"],
        email = datos["Email"],
        company = datos["Company"],
        password = datos["Password"]
    )
    
@then("compro el articulo")
def step_buy_articule(context):
    print("Llegue al final")
    
    
    
    