# Requisitos Funcionales – Módulo de Gestión de Inventarios

**Proyecto:** Sistema de Gestión de Inventarios  
**Versión:** 1.0  
**Fecha:** 23/06/2026  
**Autor:** Candidato – Prueba Técnica PTAC002-0002  

---

## Tabla de contenido
1. [Introducción](#introducción)
2. [Alcance](#alcance)
3. [Requisitos Funcionales](#requisitos-funcionales)
4. [Requisitos No Funcionales](#requisitos-no-funcionales)
5. [Reglas de Negocio](#reglas-de-negocio)

---

## Introducción

El presente documento especifica los requisitos funcionales del módulo de gestión de inventarios. Su propósito es establecer las bases para el diseño, desarrollo y validación del sistema, garantizando que todos los stakeholders tengan una visión unificada del comportamiento esperado.

---

## Alcance

El módulo cubre la gestión completa del ciclo de vida de un producto (CRUD), incluyendo visualización en tabla, exportación de datos y validaciones de formulario.

---

## Requisitos Funcionales

### RF-001 – Listar productos

| Atributo          | Detalle |
|-------------------|---------|
| **ID**            | RF-001 |
| **Nombre**        | Listar productos |
| **Descripción**   | El sistema debe mostrar una tabla paginada con todos los productos registrados. Cada fila debe presentar: Código, Nombre del producto, Fecha de creación, Estado (activo/inactivo) y Descripción. |
| **Prioridad**     | Alta |
| **Actor**         | Usuario autenticado |
| **Precondición**  | El usuario ha iniciado sesión correctamente. |
| **Flujo principal** | 1. El usuario accede al módulo de inventarios. 2. El sistema consulta los productos en base de datos. 3. El sistema renderiza la tabla con los datos obtenidos. 4. El sistema muestra controles de paginación. |
| **Flujo alterno** | Si no existen productos, el sistema muestra el mensaje: *"No hay productos registrados."* |
| **Criterios de aceptación** | ✅ La tabla muestra las 5 columnas requeridas. ✅ La paginación funciona correctamente. ✅ El estado se visualiza como etiqueta "Activo" (verde) / "Inactivo" (rojo). ✅ La tabla se carga en menos de 3 segundos. |

---

### RF-002 – Crear producto

| Atributo          | Detalle |
|-------------------|---------|
| **ID**            | RF-002 |
| **Nombre**        | Crear producto |
| **Descripción**   | El sistema debe permitir registrar un nuevo producto mediante un formulario modal. Los campos obligatorios son: Código, Nombre y Estado. La Descripción es opcional. La Fecha de creación se genera automáticamente. |
| **Prioridad**     | Alta |
| **Actor**         | Usuario autenticado |
| **Precondición**  | El usuario ha iniciado sesión. |
| **Flujo principal** | 1. El usuario hace clic en el botón "Nuevo Producto". 2. El sistema despliega el modal de registro. 3. El usuario completa los campos del formulario. 4. El usuario hace clic en "Guardar". 5. El sistema valida los datos ingresados. 6. El sistema inserta el registro en base de datos. 7. El sistema cierra el modal y actualiza la tabla. 8. El sistema muestra mensaje: *"Producto creado exitosamente."* |
| **Flujo alterno** | 5a. Si alguna validación falla, el sistema resalta el campo con error y muestra el mensaje correspondiente. No se inserta el registro. |
| **Criterios de aceptación** | ✅ El formulario valida todos los campos antes de enviar. ✅ El código no debe duplicarse. ✅ La fecha de creación se asigna automáticamente con la fecha/hora del servidor. ✅ El producto creado aparece al tope de la tabla. |

---

### RF-003 – Editar producto

| Atributo          | Detalle |
|-------------------|---------|
| **ID**            | RF-003 |
| **Nombre**        | Editar producto |
| **Descripción**   | El sistema debe permitir modificar los datos de un producto existente. El campo Código no es editable una vez creado. La Fecha de creación no es modificable. |
| **Prioridad**     | Alta |
| **Actor**         | Usuario autenticado |
| **Precondición**  | Existe al menos un producto en el sistema. |
| **Flujo principal** | 1. El usuario hace clic en el ícono de edición de un producto. 2. El sistema carga los datos actuales en el modal de edición. 3. El usuario modifica los campos deseados. 4. El usuario hace clic en "Actualizar". 5. El sistema valida los datos. 6. El sistema actualiza el registro en base de datos. 7. El sistema cierra el modal y refresca la tabla. 8. El sistema muestra mensaje: *"Producto actualizado exitosamente."* |
| **Flujo alterno** | 5a. Si la validación falla, se muestran los errores correspondientes. |
| **Criterios de aceptación** | ✅ El campo Código aparece deshabilitado en modo edición. ✅ Los cambios se reflejan inmediatamente en la tabla. ✅ Se registra fecha/hora de la última modificación. |

---

### RF-004 – Eliminar producto

| Atributo          | Detalle |
|-------------------|---------|
| **ID**            | RF-004 |
| **Nombre**        | Eliminar producto |
| **Descripción**   | El sistema debe permitir eliminar un producto del inventario. Se debe solicitar confirmación antes de ejecutar la acción. La eliminación puede ser lógica (cambio de estado a "eliminado") o física según configuración. |
| **Prioridad**     | Alta |
| **Actor**         | Usuario autenticado |
| **Precondición**  | Existe al menos un producto registrado. |
| **Flujo principal** | 1. El usuario hace clic en el ícono de eliminación. 2. El sistema muestra diálogo de confirmación: *"¿Está seguro de eliminar este producto?"*. 3. El usuario confirma. 4. El sistema elimina (lógicamente) el registro. 5. El sistema refresca la tabla. 6. El sistema muestra mensaje: *"Producto eliminado exitosamente."* |
| **Flujo alterno** | 3a. El usuario cancela → el sistema cierra el diálogo sin realizar cambios. |
| **Criterios de aceptación** | ✅ Siempre se muestra diálogo de confirmación. ✅ El producto desaparece de la tabla tras confirmación. ✅ La acción es irreversible desde la UI (no hay "deshacer"). |

---

### RF-005 – Exportar a PDF

| Atributo          | Detalle |
|-------------------|---------|
| **ID**            | RF-005 |
| **Nombre**        | Exportar productos a PDF |
| **Descripción**   | El sistema debe generar y descargar un archivo PDF con la lista completa de productos visibles en la tabla (respetando filtros activos). |
| **Prioridad**     | Media |
| **Actor**         | Usuario autenticado |
| **Precondición**  | Existen productos en el sistema. |
| **Flujo principal** | 1. El usuario hace clic en el botón "Exportar PDF". 2. El sistema genera el documento PDF con encabezado, fecha de generación y tabla de productos. 3. El navegador inicia la descarga del archivo. |
| **Criterios de aceptación** | ✅ El PDF contiene las 5 columnas de la tabla. ✅ El nombre del archivo incluye la fecha de generación (ej: `inventario_2026-06-23.pdf`). ✅ El PDF se genera en menos de 5 segundos para hasta 1000 registros. |

---

### RF-006 – Exportar a CSV

| Atributo          | Detalle |
|-------------------|---------|
| **ID**            | RF-006 |
| **Nombre**        | Exportar productos a CSV |
| **Descripción**   | El sistema debe generar y descargar un archivo CSV con los datos de productos. |
| **Prioridad**     | Media |
| **Actor**         | Usuario autenticado |
| **Criterios de aceptación** | ✅ El CSV contiene encabezados en la primera fila. ✅ Los campos con comas se encierran entre comillas dobles. ✅ La codificación es UTF-8 con BOM para compatibilidad con Excel. |

---

### RF-007 – Exportar a Excel

| Atributo          | Detalle |
|-------------------|---------|
| **ID**            | RF-007 |
| **Nombre**        | Exportar productos a Excel |
| **Descripción**   | El sistema debe generar y descargar un archivo .xlsx con los datos de productos, incluyendo formato de encabezados. |
| **Prioridad**     | Media |
| **Actor**         | Usuario autenticado |
| **Criterios de aceptación** | ✅ El archivo .xlsx abre correctamente en Microsoft Excel y LibreOffice. ✅ Los encabezados tienen formato en negrita. ✅ Las columnas tienen ancho ajustado al contenido. |

---

### RF-008 – Validaciones de formulario

| Atributo          | Detalle |
|-------------------|---------|
| **ID**            | RF-008 |
| **Nombre**        | Validaciones de campos del formulario |
| **Descripción**   | El sistema debe aplicar las siguientes validaciones antes de crear o editar un producto. |
| **Prioridad**     | Alta |
| **Reglas de validación** | **Código:** Obligatorio. Máximo 20 caracteres alfanuméricos. No permite caracteres especiales. Único en el sistema. **Nombre:** Obligatorio. Máximo 150 caracteres alfanuméricos. **Descripción:** Opcional. Máximo 500 caracteres alfanuméricos. **Estado:** Obligatorio. Valor enum: `activo` / `inactivo`. |
| **Criterios de aceptación** | ✅ Se muestra mensaje de error específico por campo. ✅ El botón "Guardar" no ejecuta la acción si hay errores. ✅ Los mensajes de error desaparecen cuando el usuario corrige el campo. |

---

### RF-009 – Búsqueda y filtrado

| Atributo          | Detalle |
|-------------------|---------|
| **ID**            | RF-009 |
| **Nombre**        | Búsqueda y filtrado de productos |
| **Descripción**   | El sistema debe permitir buscar productos por código, nombre o descripción, y filtrar por estado. |
| **Prioridad**     | Media |
| **Criterios de aceptación** | ✅ La búsqueda es en tiempo real (sin recargar página). ✅ El filtro de estado permite: Todos / Activo / Inactivo. ✅ La exportación respeta los filtros activos. |

---

## Requisitos No Funcionales

| ID     | Descripción | Prioridad |
|--------|-------------|-----------|
| RNF-001 | El sistema debe responder en menos de 3 segundos para operaciones CRUD sobre hasta 10,000 registros. | Alta |
| RNF-002 | La interfaz debe ser responsiva y funcionar en Chrome, Firefox, Safari y Edge (versiones actuales -1). | Alta |
| RNF-003 | Las contraseñas y datos sensibles deben transmitirse por HTTPS. | Alta |
| RNF-004 | El sistema debe ser accesible según WCAG 2.1 nivel AA. | Media |
| RNF-005 | El código fuente debe seguir el estándar de codificación del equipo y contar con cobertura de pruebas ≥ 80%. | Media |

---

## Reglas de Negocio

| ID   | Regla |
|------|-------|
| RN-001 | El código de producto es único e irrepetible en todo el sistema. |
| RN-002 | Un producto eliminado lógicamente no aparece en la tabla principal pero se conserva en base de datos para auditoría. |
| RN-003 | La fecha de creación la asigna el servidor; el usuario no puede modificarla. |
| RN-004 | Solo usuarios con rol "Administrador" o "Inventarios" pueden crear, editar o eliminar productos. Usuarios con rol "Lectura" solo pueden ver y exportar. |
