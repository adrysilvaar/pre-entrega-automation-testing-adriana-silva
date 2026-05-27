import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils import helpers

@pytest.fixture
def driver():
    """Fixture para inicializar el WebDriver antes de cada test y cerrarlo al finalizar."""
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    _driver = webdriver.Chrome(service=service, options=options)
    yield _driver
    _driver.quit()

# --- OBLIGATORIO: Automatización de Login ---
def test_login_exitoso(driver):
    try:
        helpers.login_exitoso(driver, "standard_user", "secret_sauce")
        
        # Validaciones de login exitoso
        assert helpers.INVENTORY_URL in driver.current_url, "No se redirigió a la URL de inventario"
        
        elemento_titulo = helpers.esperar_elemento(driver, helpers.HEADER_TITLE)
        assert elemento_titulo.text == "Products", "El título de la página no es 'Products'"
        
    except AssertionError as e:
        helpers.tomar_captura_error(driver, "test_login_exitoso")
        raise e

# --- OBLIGATORIO: Navegación y Verificación del Catálogo ---
def test_verificacion_catalogo(driver):
    try:
        # Login previo requerido para ver el catálogo
        helpers.login_exitoso(driver, "standard_user", "secret_sauce")
        
        # 1. Validar título de la página
        assert "Swag Labs" in driver.title, "El título del HTML no contiene 'Swag Labs'"
        
        # 2. Validar presencia de elementos clave de la interfaz
        assert helpers.esperar_elemento(driver, helpers.BURGER_MENU).is_displayed(), "Menú hamburguesa no visible"
        assert helpers.esperar_elemento(driver, helpers.FILTER_CONTAINER).is_displayed(), "Filtro de productos no visible"
        
        # 3. Validar presencia de productos y listar el primero
        primer_nombre = helpers.esperar_elemento(driver, helpers.FIRST_ITEM_NAME).text
        primer_precio = helpers.esperar_elemento(driver, helpers.FIRST_ITEM_PRICE).text
        
        assert len(primer_nombre) > 0, "El nombre del primer producto está vacío"
        print(f"\n[CATÁLOGO] Primer producto detectado: {primer_nombre} - Precio: {primer_precio}")
        
    except AssertionError as e:
        helpers.tomar_captura_error(driver, "test_verificacion_catalogo")
        raise e

# --- OBLIGATORIO: Interacción con Productos (Carrito) ---
def test_interaccion_carrito(driver):
    try:
        helpers.login_exitoso(driver, "standard_user", "secret_sauce")
        
        # 1. Obtener el nombre del primer producto antes de añadirlo
        nombre_esperado = helpers.esperar_elemento(driver, helpers.FIRST_ITEM_NAME).text
        
        # 2. Añadir producto al carrito
        helpers.esperar_elemento(driver, helpers.FIRST_ITEM_ADD_BTN).click()
        
        # 3. Verificar que el contador se incremente a "1"
        contador = helpers.esperar_elemento(driver, helpers.CART_BADGE).text
        assert contador == "1", f"El contador del carrito muestra {contador} en lugar de 1"
        
        # 4. Navegar al carrito
        helpers.esperar_elemento(driver, helpers.CART_LINK).click()
        assert helpers.CART_URL in driver.current_url, "No se redirigió a la página del carrito"
        
        # 5. Comprobar que el producto en el carrito coincida
        nombre_en_carrito = helpers.esperar_elemento(driver, helpers.CART_ITEM_NAME).text
        assert nombre_en_carrito == nombre_esperado, f"El producto en el carrito ({nombre_en_carrito}) no coincide con el añadido ({nombre_esperado})"
        
    except AssertionError as e:
        helpers.tomar_captura_error(driver, "test_interaccion_carrito")
        raise e