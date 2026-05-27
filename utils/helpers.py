from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

# --- LOCALIZADORES (Elementos Web) ---
LOGIN_URL = "https://www.saucedemo.com/"
INVENTORY_URL = "https://www.saucedemo.com/inventory.html"
CART_URL = "https://www.saucedemo.com/cart.html"

# Login Page
USERNAME_INPUT = (By.ID, "user-name")
PASSWORD_INPUT = (By.ID, "password")
LOGIN_BUTTON = (By.ID, "login-button")

# Inventory Page
HEADER_TITLE = (By.CLASS_NAME, "title")
BURGER_MENU = (By.ID, "react-burger-menu-btn")
FILTER_CONTAINER = (By.CLASS_NAME, "product_sort_container")
INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")

# Primer Producto
FIRST_ITEM_NAME = (By.XPATH, "(//div[@class='inventory_item_name '])[1]")
FIRST_ITEM_PRICE = (By.XPATH, "(//div[@class='inventory_item_price'])[1]")
FIRST_ITEM_ADD_BTN = (By.XPATH, "(//button[contains(@id, 'add-to-cart')])[1]")

# Carrito
CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")


# --- FUNCIONES AUXILIARES ---

def esperar_elemento(driver, localizador, timeout=10):
    """Espera explícitamente a que un elemento sea visible en el DOM."""
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(localizador))

def login_exitoso(driver, usuario, contrasenia):
    """Automatiza el flujo de inicio de sesión."""
    driver.get(LOGIN_URL)
    esperar_elemento(driver, USERNAME_INPUT).send_keys(usuario)
    esperar_elemento(driver, PASSWORD_INPUT).send_keys(contrasenia)
    esperar_elemento(driver, LOGIN_BUTTON).click()

def tomar_captura_error(driver, nombre_test):
    """Guarda una captura de pantalla en la carpeta reports si un test falla."""
    os.makedirs("reports", exist_ok=True)
    ruta = f"reports/fallback_{nombre_test}.png"
    driver.save_screenshot(ruta)
    print(f"\n[EVIDENCIA] Captura de pantalla guardada en: {ruta}")