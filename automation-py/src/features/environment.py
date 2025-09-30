import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def before_all(context):
    context.base_url = os.getenv("BASE_URL", "https://demo.nopcommerce.com/")
    

def before_scenario(context, scenario):
    options = Options()
    context.driver = webdriver.Chrome(
        service = Service(ChromeDriverManager().install()), 
        options = options
    )
    
    context.driver.maximize_window()
    
    def after_scenario(context, scenario):
        context.driver.quit()