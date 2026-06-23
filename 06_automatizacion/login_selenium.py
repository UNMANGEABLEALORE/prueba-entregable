"""
PRUEBA TÉCNICA – PTAC002-0002
Script de automatización: Flujo de inicio de sesión
Ambiente: https://qa.nuevoerp.co
Herramienta: Selenium WebDriver + Python

Instalación:
    pip install selenium webdriver-manager

Ejecución:
    python login_selenium.py
"""

import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

# ─── Configuración ─────────────────────────────────────────────────────────
BASE_URL   = "https://qa.nuevoerp.co"
USER_EMAIL = "pruebas.aleerp2023@sinergiaonline.com"
PASSWORD   = "Sinergia_2023-"
TIMEOUT    = 15  # segundos para espera explícita


# ─── Utilidades ────────────────────────────────────────────────────────────
def get_driver(headless: bool = False) -> webdriver.Chrome:
    """Inicializa el driver de Chrome."""
    options = Options()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1366,768")
    options.add_argument("--disable-notifications")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)
    return driver


def find_email_field(driver):
    """Intenta localizar el campo de email/usuario con múltiples selectores."""
    selectors = [
        (By.CSS_SELECTOR, 'input[type="email"]'),
        (By.CSS_SELECTOR, 'input[name="email"]'),
        (By.CSS_SELECTOR, 'input[placeholder*="correo"]'),
        (By.CSS_SELECTOR, 'input[placeholder*="usuario"]'),
        (By.CSS_SELECTOR, 'input[id*="email"]'),
        (By.CSS_SELECTOR, 'input[id*="user"]'),
    ]
    for by, selector in selectors:
        try:
            el = driver.find_element(by, selector)
            if el.is_displayed():
                return el
        except NoSuchElementException:
            continue
    raise NoSuchElementException("No se encontró el campo de email/usuario.")


def find_password_field(driver):
    """Localiza el campo de contraseña."""
    return driver.find_element(By.CSS_SELECTOR, 'input[type="password"]')


def find_submit_button(driver):
    """Localiza el botón de envío del formulario."""
    selectors = [
        (By.CSS_SELECTOR, 'button[type="submit"]'),
        (By.XPATH, '//button[contains(translate(text(),"ABCDEFGHIJKLMNOPQRSTUVWXYZ","abcdefghijklmnopqrstuvwxyz"), "ingres")]'),
        (By.XPATH, '//button[contains(translate(text(),"ABCDEFGHIJKLMNOPQRSTUVWXYZ","abcdefghijklmnopqrstuvwxyz"), "iniciar")]'),
        (By.XPATH, '//button[contains(translate(text(),"ABCDEFGHIJKLMNOPQRSTUVWXYZ","abcdefghijklmnopqrstuvwxyz"), "entrar")]'),
        (By.XPATH, '//input[@type="submit"]'),
    ]
    for by, selector in selectors:
        try:
            el = driver.find_element(by, selector)
            if el.is_displayed():
                return el
        except NoSuchElementException:
            continue
    raise NoSuchElementException("No se encontró el botón de envío.")


# ─── Suite de pruebas ───────────────────────────────────────────────────────
class TestLogin(unittest.TestCase):

    def setUp(self):
        """Inicializa el driver y navega al login antes de cada prueba."""
        self.driver = get_driver(headless=False)  # headless=True para CI/CD
        self.wait   = WebDriverWait(self.driver, TIMEOUT)
        self.driver.get(BASE_URL)
        print(f"\n→ Navegando a {BASE_URL}")

    def tearDown(self):
        """Cierra el navegador tras cada prueba."""
        self.driver.quit()

    # ── TC-01: Página de login carga correctamente ──────────────────────────
    def test_01_page_loads(self):
        """La página de login debe cargar y mostrar los campos de autenticación."""
        print("TC-01: Verificando carga de página de login...")

        self.assertIn("http", self.driver.current_url)
        self.assertNotEqual(self.driver.title, "")

        email_field    = find_email_field(self.driver)
        password_field = find_password_field(self.driver)
        submit_btn     = find_submit_button(self.driver)

        self.assertTrue(email_field.is_displayed(),    "Campo email no visible")
        self.assertTrue(password_field.is_displayed(), "Campo contraseña no visible")
        self.assertTrue(submit_btn.is_displayed(),     "Botón de envío no visible")

        print("✅ TC-01 PASS – Página de login carga correctamente")

    # ── TC-02: Login exitoso ─────────────────────────────────────────────────
    def test_02_successful_login(self):
        """El usuario debe poder iniciar sesión con credenciales válidas."""
        print("TC-02: Verificando login exitoso...")

        email_field    = find_email_field(self.driver)
        password_field = find_password_field(self.driver)
        submit_btn     = find_submit_button(self.driver)

        email_field.clear()
        email_field.send_keys(USER_EMAIL)

        password_field.clear()
        password_field.send_keys(PASSWORD)

        submit_btn.click()

        # Esperar a que la URL cambie (máx. TIMEOUT segundos)
        try:
            self.wait.until(lambda d: "/login" not in d.current_url.lower())
            print(f"  URL después del login: {self.driver.current_url}")
        except TimeoutException:
            self.fail("Login no redirigió a otra página — posibles credenciales erróneas o cambio en la UI")

        # Verificar que el dashboard sea visible
        try:
            self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "nav, .sidebar, .dashboard, [class*='menu']"))
            )
        except TimeoutException:
            self.fail("Dashboard no cargó después del login")

        print("✅ TC-02 PASS – Login exitoso")

    # ── TC-03: Login con contraseña incorrecta ───────────────────────────────
    def test_03_invalid_password(self):
        """Login con contraseña incorrecta debe mostrar mensaje de error."""
        print("TC-03: Verificando mensaje de error con contraseña incorrecta...")

        email_field    = find_email_field(self.driver)
        password_field = find_password_field(self.driver)
        submit_btn     = find_submit_button(self.driver)

        email_field.clear()
        email_field.send_keys(USER_EMAIL)

        password_field.clear()
        password_field.send_keys("ContraseñaIncorrecta999")

        submit_btn.click()
        time.sleep(3)  # Dar tiempo al servidor para responder

        body_text  = self.driver.find_element(By.TAG_NAME, "body").text.lower()
        error_keywords = ["incorrecto", "inválido", "error", "wrong", "failed", "credencial"]
        has_error  = any(kw in body_text for kw in error_keywords)

        # Alternativa: buscar elementos con clase de error
        if not has_error:
            try:
                self.driver.find_element(By.CSS_SELECTOR, "[class*='error'], [class*='alert'], [role='alert']")
                has_error = True
            except NoSuchElementException:
                pass

        self.assertTrue(has_error, "No se encontró mensaje de error para credenciales inválidas")
        print("✅ TC-03 PASS – Mensaje de error visible")

    # ── TC-04: Campos vacíos ─────────────────────────────────────────────────
    def test_04_empty_fields(self):
        """Enviar formulario vacío debe mostrar validaciones."""
        print("TC-04: Verificando validación de campos vacíos...")

        submit_btn = find_submit_button(self.driver)
        submit_btn.click()
        time.sleep(2)

        body_text = self.driver.find_element(By.TAG_NAME, "body").text.lower()
        validation_keywords = ["requerid", "obligatori", "empty", "required", "complete"]
        has_validation = any(kw in body_text for kw in validation_keywords)

        # Verificar validación HTML5
        email_field = find_email_field(self.driver)
        is_invalid  = self.driver.execute_script(
            "return arguments[0].validity && !arguments[0].validity.valid;", email_field
        )

        self.assertTrue(has_validation or is_invalid, "No se validan los campos vacíos")
        print("✅ TC-04 PASS – Validación de campos vacíos activa")

    # ── TC-05: Campo contraseña enmascarado ──────────────────────────────────
    def test_05_password_masked(self):
        """El campo contraseña debe tener type='password' para enmascarar el texto."""
        print("TC-05: Verificando enmascaramiento del campo contraseña...")

        password_field = find_password_field(self.driver)
        field_type     = password_field.get_attribute("type")

        self.assertEqual(field_type, "password", "El campo de contraseña no está enmascarado")
        print("✅ TC-05 PASS – Campo contraseña enmascarado correctamente")

    # ── TC-06: HTTPS ─────────────────────────────────────────────────────────
    def test_06_https_protocol(self):
        """La URL del login debe usar HTTPS."""
        print("TC-06: Verificando protocolo HTTPS...")

        self.assertTrue(
            self.driver.current_url.startswith("https://"),
            f"La URL no usa HTTPS: {self.driver.current_url}"
        )
        print("✅ TC-06 PASS – Protocolo HTTPS verificado")

    # ── TC-07: Email inválido ────────────────────────────────────────────────
    def test_07_invalid_email_format(self):
        """Un email con formato inválido debe ser rechazado."""
        print("TC-07: Verificando rechazo de email con formato inválido...")

        email_field    = find_email_field(self.driver)
        password_field = find_password_field(self.driver)
        submit_btn     = find_submit_button(self.driver)

        email_field.clear()
        email_field.send_keys("emailsinformato")
        password_field.send_keys(PASSWORD)
        submit_btn.click()
        time.sleep(2)

        # Verificar que sigue en la página de login
        current_url = self.driver.current_url
        still_on_login = "login" in current_url.lower() or current_url == BASE_URL or current_url == BASE_URL + "/"

        # Verificar validación HTML5
        is_invalid = self.driver.execute_script(
            "return arguments[0].validity && !arguments[0].validity.valid;", email_field
        )

        self.assertTrue(still_on_login or is_invalid, "Email inválido fue aceptado por el formulario")
        print("✅ TC-07 PASS – Email inválido rechazado correctamente")


# ─── Main ───────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 60)
    print("  Automatización de Login – Prueba Técnica PTAC002-0002")
    print(f"  URL: {BASE_URL}")
    print("=" * 60)

    # Crear suite en orden específico
    loader = unittest.TestLoader()
    loader.sortTestMethodsUsing = lambda a, b: (int(a[5:7]) > int(b[5:7])) - (int(a[5:7]) < int(b[5:7]))

    suite = unittest.TestLoader().loadTestsFromTestCase(TestLogin)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Resumen
    total   = result.testsRun
    failed  = len(result.failures) + len(result.errors)
    passed  = total - failed
    print("\n" + "=" * 60)
    print(f"  RESULTADO: {passed}/{total} pruebas exitosas")
    if failed:
        print(f"  FALLIDAS:  {failed}")
    print("=" * 60)

    exit(0 if result.wasSuccessful() else 1)
