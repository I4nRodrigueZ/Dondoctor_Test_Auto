import json #se importa la librería json para manejar archivos JSON
from selenium.webdriver import Keys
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

#------------------------PRIMERA PESTAÑA-----------------------------------------#

driver.get("https://www.youtube.com/") #Se abre la página de Google
time.sleep(5) #Espera 5 segundos

TxtBuscar = driver.find_element(By.XPATH,"//input[@placeholder='Buscar']") #Se busca el campo de texto para buscar
TxtBuscar.send_keys("Hola soy german") #Se escribe el texto en el campo de búsqueda
TxtBuscar.send_keys(Keys.ENTER) #Se presiona la tecla Enter

print("Window I", driver.title) #Se imprime el título de la página
time.sleep(10) #Espera 10 segundos

#------------------------SEGUNDA PESTAÑA-----------------------------------------#

driver.execute_script("window.open('');") #Se abre una nueva pestaña
tabs = driver.window_handles #Se obtienen las pestañas abiertas a traves de la variable tabs
driver.switch_to.window(tabs[1]) #Se cambia a la segunda pestaña
driver.get("https://thinking-tester-contact-list.herokuapp.com/") #Se abre la página de Google
usernameTxt = driver.find_element(By.XPATH,"//input[@placeholder='Email']") #Se busca el campo de texto para el usuario
time.sleep(1) #Espera 1 segundos
usernameTxt.send_keys("Segunda Pestaña") #Se escribe el usuario en el campo de texto
print("Window II", driver.title) #Se imprime el título de la página
time.sleep(5) #Espera 5 segundos
driver.switch_to.window(tabs[0]) #Se cambia a la primera pestaña
print("Again in Window I", driver.title) #Se imprime el título de la página
time.sleep(5) #Espera 5 segundos
driver.refresh() #Refresca la página actual

driver.quit() #Cierra el navegador


