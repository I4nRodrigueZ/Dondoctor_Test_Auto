import time
import os
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

class BuyPages:
    def __init__(self, driver: WebDriver, base_url: str):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.evidencias_dir = "evidencias"
        os.makedirs(self.evidencias_dir, exist_ok=True)
        self.step_idx = 0
        self.wait = WebDriverWait(self.driver, 10)
        
    def screenshot(self, nombre: str):
        self.step_idx += 1
        timestamp = datetime.now().strftime("%H%M%S")
        filename = f"{self.step_idx:02d}_{nombre}_{timestamp}.png"
        path = os.path.join(self.evidencias_dir, filename)
        self.driver.save_screenshot(path)
        print(f"Evidencia: {path}")
        
    def wait_and_click(self, by, locator):
        elem = self.wait.until(EC.element_to_be_clickable((by, locator)))
        elem.click()
        self.screenshot(f"click_{locator.replace(' ', '_')}")  
        
    def open(self):
        self.driver.get(self.base_url)
        self.screenshot("abrir_pagina")
        
    def stepsTestBuy(self, first_name: str, lastName: str, email: str, company: str, password: str):    
        Select(self.driver.find_element(By.ID, "customerCurrency")).select_by_visible_text("Euro")
        self.screenshot("seleccionar_moneda")
        time.sleep(2)
        self.wait_and_click(By.XPATH, "//a[contains(text(),'Log in')]")
        self.screenshot("click_login")
        self.wait_and_click(By.XPATH, "//button[@class='button-1 register-button']")
        self._screenshot("click_register")
        self.wait_and_click(By.XPATH, "//input[@value='M']")
        self.screenshot("click_genero")
        self.driver.find_element(By.ID, "FirstName").send_keys(first_name)
        self.screenshot("ingresar_nombre")
        time.sleep(2)
        self.driver.find_element(By.ID, "LastName").send_keys(lastName)
        self.screenshot("ingresar_apellido")
        time.sleep(2)
        self.driver.find_element(By.ID, "Email").send_keys(email)
        self.screenshot("ingresar_email")
        time.sleep(2)
        self.driver.find_element(By.ID, "Company").send_keys(company)
        self.screenshot("ingresar_empresa")
        self.driver.find_element(By.ID, "Password").send_keys(password)
        self.screenshot("ingresar_password")
        time.sleep(2)
        self.driver.find_element(By.ID, "ConfirmPassword").send_keys(password)
        self.screenshot("confirmar_password")
        time.sleep(5)
        self.wait_and_click(By.XPATH, "//button[@class='button-1 register-next-step-button']")
        self.screenshot("click_registrarse")
        time.sleep(5)
        