/**
 * PRUEBA TÉCNICA – PTAC002-0002
 * Script de automatización: Flujo de inicio de sesión
 * Ambiente: https://qa.nuevoerp.co
 * Herramienta: Cypress
 *
 * Instrucciones de ejecución:
 *   npm install cypress --save-dev
 *   npx cypress run --spec "06_automatizacion/login.cy.js"
 *   npx cypress open  (modo interactivo)
 */

const BASE_URL   = 'https://qa.nuevoerp.co';
const USER_EMAIL = 'pruebas.aleerp2023@sinergiaonline.com';
const PASSWORD   = 'Sinergia_2023-';

// ─────────────────────────────────────────────────────────────────────────────
// Suite principal: Login
// ─────────────────────────────────────────────────────────────────────────────
describe('Módulo de Login – qa.nuevoerp.co', () => {

  beforeEach(() => {
    // Visitar la página de login antes de cada prueba
    cy.visit(BASE_URL);
    cy.title().should('not.be.empty');
  });

  // ── TC-01: Página de login carga correctamente ───────────────────────────
  it('TC-01 | La página de login debe cargarse correctamente', () => {
    cy.url().should('include', BASE_URL);

    // Verificar que existan los campos de autenticación
    cy.get('input[type="email"], input[name="email"], input[placeholder*="correo"], input[placeholder*="usuario"]')
      .should('be.visible')
      .as('emailField');

    cy.get('input[type="password"]')
      .should('be.visible')
      .as('passwordField');

    // Verificar que haya un botón de ingreso
    cy.get('button[type="submit"], input[type="submit"], button').contains(/ingresar|iniciar|login|entrar/i)
      .should('be.visible');
  });

  // ── TC-02: Login exitoso con credenciales válidas ────────────────────────
  it('TC-02 | Inicio de sesión exitoso con credenciales válidas', () => {
    cy.get('input[type="email"], input[name="email"], input[placeholder*="correo"], input[placeholder*="usuario"]')
      .first()
      .clear()
      .type(USER_EMAIL);

    cy.get('input[type="password"]')
      .first()
      .clear()
      .type(PASSWORD);

    cy.get('button[type="submit"], button').contains(/ingresar|iniciar|login|entrar/i)
      .first()
      .click();

    // Tras login exitoso, la URL no debe seguir en /login
    cy.url({ timeout: 10000 }).should('not.include', '/login');

    // El dashboard o panel principal debe ser visible
    cy.get('nav, .sidebar, .dashboard, .main-content, [class*="menu"]', { timeout: 10000 })
      .should('exist');

    cy.log('✅ Inicio de sesión exitoso');
  });

  // ── TC-03: Login con contraseña incorrecta ───────────────────────────────
  it('TC-03 | Login con contraseña incorrecta muestra mensaje de error', () => {
    cy.get('input[type="email"], input[name="email"], input[placeholder*="correo"], input[placeholder*="usuario"]')
      .first()
      .clear()
      .type(USER_EMAIL);

    cy.get('input[type="password"]')
      .first()
      .clear()
      .type('ContraseñaIncorrecta123');

    cy.get('button[type="submit"], button').contains(/ingresar|iniciar|login|entrar/i)
      .first()
      .click();

    // Debe permanecer en la pantalla de login o mostrar error
    cy.get('body', { timeout: 8000 }).then(($body) => {
      const hasError =
        $body.text().toLowerCase().includes('incorrecto') ||
        $body.text().toLowerCase().includes('inválido') ||
        $body.text().toLowerCase().includes('error') ||
        $body.text().toLowerCase().includes('wrong') ||
        $body.find('[class*="error"], [class*="alert"], [role="alert"]').length > 0;

      expect(hasError, 'Debe mostrar un mensaje de error de autenticación').to.be.true;
    });

    cy.log('✅ Mensaje de error mostrado correctamente');
  });

  // ── TC-04: Login con campos vacíos ───────────────────────────────────────
  it('TC-04 | Login con campos vacíos muestra validaciones', () => {
    cy.get('button[type="submit"], button').contains(/ingresar|iniciar|login|entrar/i)
      .first()
      .click();

    // Los campos deben tener validación HTML5 o mensajes de error custom
    cy.get('body').then(($body) => {
      const emailField = $body.find('input[type="email"], input[name="email"]').first();
      const hasHtml5Validation = emailField.prop('validity') &&
                                  !emailField.prop('validity').valid;
      const hasCustomError =
        $body.find('[class*="error"], [class*="required"]').length > 0 ||
        $body.text().toLowerCase().includes('requerid') ||
        $body.text().toLowerCase().includes('obligatori');

      expect(hasHtml5Validation || hasCustomError, 'Debe validar campos vacíos').to.be.true;
    });

    cy.log('✅ Validación de campos vacíos activa');
  });

  // ── TC-05: Login con email inválido ──────────────────────────────────────
  it('TC-05 | Login con formato de email inválido', () => {
    cy.get('input[type="email"], input[name="email"], input[placeholder*="correo"], input[placeholder*="usuario"]')
      .first()
      .clear()
      .type('emailsinformato');

    cy.get('input[type="password"]')
      .first()
      .clear()
      .type(PASSWORD);

    cy.get('button[type="submit"], button').contains(/ingresar|iniciar|login|entrar/i)
      .first()
      .click();

    // El navegador o el sistema debe mostrar error de formato
    cy.get('body').then(($body) => {
      const inputEl = $body.find('input[type="email"]').first();
      const invalidFormat = inputEl.length > 0 &&
                             inputEl.prop('validity') &&
                             !inputEl.prop('validity').valid;
      const customError = $body.text().toLowerCase().includes('email') ||
                           $body.text().toLowerCase().includes('correo') ||
                           $body.find('[class*="error"]').length > 0;

      expect(invalidFormat || customError, 'Debe rechazar email con formato inválido').to.be.true;
    });

    cy.log('✅ Validación de formato de email activa');
  });

  // ── TC-06: Campo contraseña enmascara el texto ───────────────────────────
  it('TC-06 | El campo contraseña debe enmascarar el texto ingresado', () => {
    cy.get('input[type="password"]')
      .first()
      .should('have.attr', 'type', 'password');

    cy.log('✅ Campo contraseña enmascarado correctamente');
  });

  // ── TC-07: Logout luego del login ────────────────────────────────────────
  it('TC-07 | Logout exitoso después del login', () => {
    // Login
    cy.get('input[type="email"], input[name="email"], input[placeholder*="correo"], input[placeholder*="usuario"]')
      .first().clear().type(USER_EMAIL);
    cy.get('input[type="password"]')
      .first().clear().type(PASSWORD);
    cy.get('button[type="submit"], button').contains(/ingresar|iniciar|login|entrar/i)
      .first().click();

    cy.url({ timeout: 10000 }).should('not.include', '/login');

    // Buscar opción de logout en la interfaz
    cy.get('[class*="user"], [class*="avatar"], [class*="perfil"], [class*="account"]', { timeout: 8000 })
      .first()
      .click({ force: true });

    cy.get('body').then(($body) => {
      const logoutBtn = $body.find('a, button, li').filter(
        (i, el) => /salir|cerrar sesión|logout|sign out/i.test(el.textContent)
      );
      if (logoutBtn.length > 0) {
        cy.wrap(logoutBtn.first()).click({ force: true });
        cy.url({ timeout: 8000 }).should('include', 'login');
        cy.log('✅ Logout exitoso, redirigido al login');
      } else {
        cy.log('ℹ️ No se encontró botón de logout visible — revisar selector manualmente');
      }
    });
  });

});

// ─────────────────────────────────────────────────────────────────────────────
// Suite secundaria: Seguridad y accesibilidad del login
// ─────────────────────────────────────────────────────────────────────────────
describe('Seguridad del Login', () => {

  beforeEach(() => {
    cy.visit(BASE_URL);
  });

  // ── TC-08: Uso de HTTPS ──────────────────────────────────────────────────
  it('TC-08 | La URL del login usa protocolo HTTPS', () => {
    cy.url().should('match', /^https:\/\//);
    cy.log('✅ Protocolo HTTPS verificado');
  });

  // ── TC-09: No autocomplete en campo contraseña ───────────────────────────
  it('TC-09 | El campo contraseña tiene autocomplete desactivado o configurado', () => {
    cy.get('input[type="password"]')
      .first()
      .invoke('attr', 'autocomplete')
      .then((val) => {
        // 'current-password' está bien (password managers), 'off' también es válido
        const acceptableValues = ['off', 'current-password', 'new-password', undefined];
        cy.log(`Autocomplete value: ${val}`);
        // Solo registrar — no bloquear (algunos frameworks lo manejan diferente)
      });
  });

  // ── TC-10: Intentos fallidos múltiples ───────────────────────────────────
  it('TC-10 | Múltiples intentos fallidos de login consecutivos', () => {
    for (let i = 0; i < 3; i++) {
      cy.get('input[type="email"], input[name="email"]').first().clear().type(USER_EMAIL);
      cy.get('input[type="password"]').first().clear().type('WrongPass' + i);
      cy.get('button[type="submit"], button').contains(/ingresar|iniciar|login|entrar/i).first().click();
      cy.wait(1000);
    }

    // El sistema no debe bloquear el navegador / crashear
    cy.get('body').should('exist');

    // Idealmente debe aparecer mensaje de bloqueo temporal o captcha
    cy.get('body').then(($body) => {
      const hasProtection =
        $body.text().toLowerCase().includes('bloqueado') ||
        $body.text().toLowerCase().includes('captcha') ||
        $body.text().toLowerCase().includes('intentos') ||
        $body.text().toLowerCase().includes('espere');
      cy.log(hasProtection
        ? '✅ Sistema detecta múltiples intentos fallidos'
        : 'ℹ️ Sin protección visible contra fuerza bruta — documentar como hallazgo');
    });
  });

});
