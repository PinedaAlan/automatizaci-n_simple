from selenium.webdriver.common.by import By
from time import sleep

def obtener_clima(driver, consulta):
    driver.get(f"https://www.google.com/search?q=clima+{consulta}")
    sleep(2)

    try:
        ciudad = driver.find_element(By.CSS_SELECTOR, "div#wob_loc").text
        temperatura = driver.find_element(By.CSS_SELECTOR, "span#wob_tm").text
        condicion = driver.find_element(By.CSS_SELECTOR, "span#wob_dc").text

        return f"Actualmente en {ciudad} hay {temperatura}°C y el cielo está {condicion.lower()}."
    except Exception:
        return "No se pudo obtener el clima en este momento."
