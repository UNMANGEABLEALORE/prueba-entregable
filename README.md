# Prueba Técnica – Analista de Calidad
## Módulo de Gestión de Inventarios
**Código:** PTAC002-0002 | **Versión:** 2

---

## Estructura del entregable

```
├── 01_requisitos/
│   └── requisitos_funcionales.md        # RF documentados con ID, descripción, prioridad y criterios
├── 02_historias_usuario/
│   └── historias_usuario.md             # Mínimo 3 HU con criterios de aceptación
├── 03_mockups/
│   └── mockups.html                     # Mockups interactivos (tabla principal + modal)
├── 04_diagrama_er/
│   └── diagrama_er.html                 # Diagrama E-R visual (HTML/SVG)
├── 05_casos_prueba/
│   └── casos_prueba.md                  # Caja negra + análisis de valor límite
├── 06_automatizacion/
│   └── login.cy.js                      # Script Cypress – flujo de inicio de sesión
│   └── login_selenium.py                # Script Selenium – flujo de inicio de sesión
└── README.md
```

## Cómo ejecutar la automatización

### Cypress
```bash
npm install cypress --save-dev
npx cypress open
# o en modo headless:
npx cypress run --spec "06_automatizacion/login.cy.js"
```

### Selenium (Python)
```bash
pip install selenium webdriver-manager
python 06_automatizacion/login_selenium.py
```
