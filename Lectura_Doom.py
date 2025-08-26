import time
import os
import json
from seleniumwire import webdriver  # Usamos seleniumwire en lugar de selenium
from selenium.webdriver.common.by import By

# --- Carpeta de salida ---
output_folder = "capturas"
os.makedirs(output_folder, exist_ok=True)

# --- Configuración del driver con Selenium Wire ---
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(seleniumwire_options={}, options=options)

# --- Abre tu página ---
driver.get("https://livelis-frontend-annar-demo.azurewebsites.net/#/login")

print("⚠️ Completa manualmente las acciones (login, navegar, etc.)")
print("✅ El script capturará snapshots y peticiones cada 10 segundos...")
print("⏹ Para detenerlo, presiona CTRL+C\n")

snapshot = 1
while True:
    try:
        # --- Guardar HTML completo ---
        html = driver.page_source
        with open(os.path.join(output_folder, f"snapshot_{snapshot}.html"), "w", encoding="utf-8") as f:
            f.write(html)

        # --- Guardar elementos (inputs, botones, links) ---
        with open(os.path.join(output_folder, f"snapshot_{snapshot}_elements.txt"), "w", encoding="utf-8") as f:
            f.write(f"=== SNAPSHOT #{snapshot} ===\n\n")

            # Inputs
            f.write("📌 INPUTS ENCONTRADOS:\n")
            inputs = driver.find_elements(By.TAG_NAME, "input")
            for i, inp in enumerate(inputs, start=1):
                f.write(f"Input #{i}\n")
                f.write(f" type: {inp.get_attribute('type')}\n")
                f.write(f" id: {inp.get_attribute('id')}\n")
                f.write(f" name: {inp.get_attribute('name')}\n")
                f.write(f" formcontrolname: {inp.get_attribute('formcontrolname')}\n")
                f.write(f" placeholder: {inp.get_attribute('placeholder')}\n")
                f.write(f" class: {inp.get_attribute('class')}\n\n")

            # Botones
            f.write("📌 BOTONES ENCONTRADOS:\n")
            botones = driver.find_elements(By.TAG_NAME, "button")
            for i, btn in enumerate(botones, start=1):
                f.write(f"Botón #{i}\n")
                f.write(f" type: {btn.get_attribute('type')}\n")
                f.write(f" text: {btn.text.strip()}\n")
                f.write(f" id: {btn.get_attribute('id')}\n")
                f.write(f" class: {btn.get_attribute('class')}\n\n")

            # Links
            f.write("📌 LINKS ENCONTRADOS:\n")
            links = driver.find_elements(By.TAG_NAME, "a")
            for i, link in enumerate(links, start=1):
                f.write(f"Link #{i}\n")
                f.write(f" href: {link.get_attribute('href')}\n")
                f.write(f" text: {link.text.strip()}\n")
                f.write(f" class: {link.get_attribute('class')}\n\n")

        # --- Guardar peticiones de red ---
        network_data = []
        for request in driver.requests:
            if request.response:
                network_data.append({
                    "method": request.method,
                    "url": request.url,
                    "status_code": request.response.status_code,
                    "request_headers": dict(request.headers),
                    "response_headers": dict(request.response.headers),
                    "body": request.body.decode('utf-8', errors='ignore') if request.body else None,
                })

        with open(os.path.join(output_folder, f"network_log_{snapshot}.json"), "w", encoding="utf-8") as f:
            json.dump(network_data, f, indent=4, ensure_ascii=False)

        print(f"✅ Snapshot #{snapshot} guardado en {output_folder}/")
        snapshot += 1
        time.sleep(10)

    except Exception as e:
        print(f"⚠️ Error en snapshot #{snapshot}: {e}")
        break