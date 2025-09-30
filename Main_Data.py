import json #se importa la librería json para manejar archivos JSON
from selenium import webdriver #se importa el webdriver de selenium

from selenium.webdriver.chrome.service import Service #Interpreta el servicio del navegador
from selenium.webdriver.chrome.options import Options #Configuración de opciones del navegador
import time
from selenium.webdriver.common.by import By #Ayuda a identificar elementos en la página

rutaDriver = r"C:\Users\User\Desktop\Automatizacion_Pruebas\Driver_Chrome\chromedriver.exe" #Ruta del chromedriver

service = Service(rutaDriver) #Se crea el servicio del navegador    
option = Options() #Se crea la configuración del navegador
option.add_argument("--start-maximized") #Inicia el navegador maximizado

driver = webdriver.Chrome(service=service, options=option) #Se crea el objeto del navegador

#------------------------SE CARGA LA CONFIGURACION JSON-----------------------------------------#

with open('DATA/config.json', "r", encoding="utf-8") as f:
    config = json.load(f)
    url = config["url"]
    userLogin = config["userLogin"]
    passLogin = config["passLogin"]
    firstNameRegister = config["firstNameRegister"]
    lastNameRegister = config["lastNameRegister"]
    emailRegister = config["emailRegister"]
    passRegister = config["passRegister"]
    
#-----------------------------------------------------------------------------------------------#

driver.get("url") #Se abre la página de Google

usernameTxt = driver.find_element(By.XPATH,"//input[@placeholder='Email']") #Se busca el campo de texto para el usuario
time.sleep(1) #Espera 1 segundos
usernameTxt.send_keys("userLogin") #Se escribe el usuario en el campo de texto
time.sleep(3) #Espera 3 segundos

passwordTxt = driver.find_element(By.ID,"password") #Se busca el campo de texto para la contraseña
time.sleep(1) #Espera 1 segundos
passwordTxt.send_keys("passLogin") #Se escribe la contraseña en el campo de texto
time.sleep(1) #Espera 3 segundos

submitBtn = driver.find_element(By.ID,"submit") #Se busca el botón de inicio de sesión # (((//button[contains(text(), 'Submit')])))
submitBtn.click() #Se hace clic en el botón de inicio de sesión
time.sleep(3) #Espera 1 segundos


labelError = driver.find_elements(By.ID,"error") #Se busca el mensaje de error

if labelError and labelError[0].is_displayed() and labelError[0].text == "Incorrect username or password": #Se verifica si el mensaje de error es el esperado
    time.sleep(2) #Espera 2 segundos
    signupBtn = driver.find_element(By.XPATH,"//button[@id='signup']") #Se busca el botón de registro
    signupBtn.click() #Se hace clic en el botón de registro
    
    firtsNameTxt = driver.find_element(By.XPATH,"//input[@id='firstName']") #Se busca el campo de texto para el nombre
    time.sleep(1) #Espera 1 segundos
    firtsNameTxt.send_keys("firstNameRegister") #Se escribe el nombre en el campo de texto
    time.sleep(1) #Espera 1 segundos
    
    LastNameTxt = driver.find_element(By.ID,"lastName") #Se busca el campo de texto para el apellido
    time.sleep(1) #Espera 1 segundos
    LastNameTxt.send_keys("lastNameRegister") #Se escribe el apellido en el campo de texto
    time.sleep(1) #Espera 1 segundos
    
    EmailTxt = driver.find_element(By.ID,"email") #Se busca el campo de texto para el correo electrónico
    time.sleep(1) #Espera 1 segundos
    EmailTxt.send_keys("emailRegister") #Se escribe el correo electrónico en el campo de texto
    time.sleep(1) #Espera 1 segundos
    
    PassTxt = driver.find_element(By.ID,"password") #Se busca el campo de texto para la contraseña
    time.sleep(1) #Espera 1 segundos
    PassTxt.send_keys("passRegister")
    time.sleep(1) #Espera 1 segundos
    
    submitBtnSignUp = driver.find_element(By.ID,"submit") #Se busca el botón de registro
    submitBtnSignUp.click() #Se hace clic en el botón de registro
    btn_logOut = driver.find_element(By.XPATH, "//button[@id='logout']")
    btn_logOut.click()
    time.sleep(10)       
else:
    tituloText = driver.find_element(By.XPATH,"//h1[contains(text(), 'Contact List')]") #Se busca el título de la página de contactos
    if tituloText.is_displayed():
        time.sleep(5) #Espera 5 segundos
        btn_logOut = driver.find_element(By.XPATH, "//button[@id='logout']")
        btn_logOut.click()
            
    
    
time.sleep(5) #Espera 5 segundos
driver.quit

