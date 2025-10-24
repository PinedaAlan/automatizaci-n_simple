from selenium.webdriver.common.by import By
from time import sleep

def obtener_precio_accion(driver, consulta):
    driver.get(f"https://www.google.com/search?q=precio+acción+{consulta}")
    sleep(2)

    try:
        empresa = driver.find_element(By.CSS_SELECTOR, "div[class='PZPZlf ssJ7i B5dxMb']").text
        precio = driver.find_element(By.CSS_SELECTOR, "span[jsname='vWLAgc']").text
        try:
            divisa = driver.find_element(By.CSS_SELECTOR, "span[jsname='ihIZgd']").text
        except:
            divisa = "USD"

        try:
            ticker = driver.find_element(By.CSS_SELECTOR, "span[class='HfMth']").text
        except:
            ticker = consulta.upper()[:4]

        return f"{empresa} [{ticker}]  ${precio} {divisa.upper()}."
    except Exception:
        return "No se pudo obtener el precio de la acción en este momento."
