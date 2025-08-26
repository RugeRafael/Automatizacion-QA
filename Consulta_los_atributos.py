from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# URL de login
url = "https://livelis-frontend-annar-demo.azurewebsites.net/#/login"

# Iniciar Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get(url)

# Esperar un poco para que cargue la página
time.sleep(5)

# Buscar todos los inputs
inputs = driver.find_elements(By.TAG_NAME, "input")

print("=== INPUTS ENCONTRADOS ===")
for i, inp in enumerate(inputs, start=1):
    print(f"\nInput #{i}")
    print("type:", inp.get_attribute("type"))
    print("id:", inp.get_attribute("id"))
    print("name:", inp.get_attribute("name"))
    print("formcontrolname:", inp.get_attribute("formcontrolname"))
    print("placeholder:", inp.get_attribute("placeholder"))
    print("class:", inp.get_attribute("class"))

driver.quit()