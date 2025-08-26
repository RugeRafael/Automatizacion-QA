from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import logging
import csv

# --- Configuración de logs ---
logging.basicConfig(
    filename="acciones.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# --- Configuración del navegador ---
driver = webdriver.Chrome()
driver.maximize_window()

# --- URL a probar ---
driver.get("https://livelis-frontend-annar-demo.azurewebsites.net/#/login")
logging.info("Página abierta correctamente")

time.sleep(3)

# --- Extraer TODOS los elementos relevantes del DOM ---
elementos = driver.find_elements(By.XPATH, "//*")

# --- Abrir CSV para guardar ---
with open("componentes_html.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Tag", "Texto", "Atributos"])

    for elem in elementos:
        try:
            tag = elem.tag_name
            texto = elem.text.strip()
            atributos = driver.execute_script(
                """
                var items = {}; 
                for (index = 0; index < arguments[0].attributes.length; ++index) {
                    items[arguments[0].attributes[index].name] = arguments[0].attributes[index].value;
                } 
                return items;
                """, elem)

            # Guardar en CSV
            writer.writerow([tag, texto, atributos])
            logging.info(f"Elemento capturado -> {tag}, attrs: {atributos}")
        except Exception as e:
            logging.error(f"No se pudo leer elemento: {e}")

# --- Login ---
try:
    user_input = driver.find_element(By.ID, "mat-input-0")
    user_input.send_keys("Rafael.ruge")
    logging.info("Usuario ingresado correctamente")
    
    pass_input = driver.find_element(By.ID, "mat-input-1")
    pass_input.send_keys("Rrug*5427")
    logging.info("Contraseña ingresada correctamente")

    login_btn = driver.find_element(By.TAG_NAME, "button")
    login_btn.click()
    logging.info("Se hizo clic en el botón de login")

except Exception as e:
    logging.error(f"Error en la automatización: {e}")

# --- Mantener navegador abierto hasta que el usuario lo decida ---
input("✅ La prueba terminó. Presiona ENTER para cerrar el navegador...")

driver.quit()
logging.info("Prueba finalizada y navegador cerrado")