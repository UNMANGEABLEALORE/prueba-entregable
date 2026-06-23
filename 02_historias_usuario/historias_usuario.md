# Historias de Usuario – Módulo de Gestión de Inventarios

**Proyecto:** Sistema de Gestión de Inventarios  
**Versión:** 1.0  
**Fecha:** 23/06/2026  

---

## HU-001 – Registrar un nuevo producto

**Como** administrador del inventario,  
**quiero** poder registrar un nuevo producto en el sistema,  
**para** mantener un catálogo actualizado de todos los artículos disponibles.

### Información general

| Campo        | Valor |
|--------------|-------|
| **ID**       | HU-001 |
| **Épica**    | Gestión de Productos |
| **Prioridad** | Alta |
| **Puntos de historia** | 5 |
| **Sprint**   | 1 |

### Criterios de aceptación

**Escenario 1 – Registro exitoso con todos los campos**
- **Dado** que el usuario está en el módulo de inventarios
- **Cuando** hace clic en "Nuevo Producto", completa todos los campos válidos y hace clic en "Guardar"
- **Entonces** el sistema guarda el producto, cierra el modal y muestra el mensaje *"Producto creado exitosamente"*
- **Y** el nuevo producto aparece en la primera posición de la tabla

**Escenario 2 – Registro exitoso sin descripción (campo opcional)**
- **Dado** que el usuario abre el formulario de nuevo producto
- **Cuando** completa Código, Nombre y Estado, deja Descripción vacía y guarda
- **Entonces** el sistema registra el producto correctamente con descripción en blanco

**Escenario 3 – Código duplicado**
- **Dado** que ya existe un producto con código "PROD001"
- **Cuando** el usuario intenta crear otro producto con el mismo código
- **Entonces** el sistema muestra el error *"El código ya existe en el sistema"* y no guarda el registro

**Escenario 4 – Código supera 20 caracteres**
- **Dado** que el usuario está en el formulario de nuevo producto
- **Cuando** ingresa un código con 21 o más caracteres y hace clic en "Guardar"
- **Entonces** el sistema muestra *"El código no puede superar 20 caracteres"* y el campo se resalta en rojo

**Escenario 5 – Nombre supera 150 caracteres**
- **Dado** que el usuario está en el formulario
- **Cuando** ingresa un nombre de 151 o más caracteres
- **Entonces** el sistema muestra *"El nombre no puede superar 150 caracteres"*

**Escenario 6 – Descripción supera 500 caracteres**
- **Dado** que el usuario ingresa una descripción
- **Cuando** el texto supera los 500 caracteres
- **Entonces** el sistema muestra *"La descripción no puede superar 500 caracteres"*

**Escenario 7 – Campos obligatorios vacíos**
- **Dado** que el formulario está abierto
- **Cuando** el usuario hace clic en "Guardar" sin completar los campos obligatorios (Código, Nombre, Estado)
- **Entonces** el sistema muestra mensajes de error en cada campo vacío y no envía el formulario

### Definición de Done (DoD)
- [ ] Formulario modal implementado con todos los campos
- [ ] Validaciones del lado cliente activas
- [ ] Validaciones del lado servidor activas
- [ ] Prueba unitaria del servicio de creación
- [ ] Prueba de integración del endpoint POST /productos
- [ ] Código revisado por par (code review)

---

## HU-002 – Exportar lista de productos

**Como** gerente de inventario,  
**quiero** exportar la lista de productos en formatos PDF, CSV y Excel,  
**para** compartir reportes con otros departamentos y realizar análisis externos.

### Información general

| Campo        | Valor |
|--------------|-------|
| **ID**       | HU-002 |
| **Épica**    | Reportes y Exportación |
| **Prioridad** | Media |
| **Puntos de historia** | 3 |
| **Sprint**   | 2 |

### Criterios de aceptación

**Escenario 1 – Exportar a PDF con datos completos**
- **Dado** que existen productos en la tabla
- **Cuando** el usuario hace clic en el botón "Exportar PDF"
- **Entonces** el navegador descarga un archivo `.pdf` con nombre `inventario_YYYY-MM-DD.pdf`
- **Y** el archivo contiene encabezado con logo/nombre del sistema, fecha de generación y tabla con las 5 columnas

**Escenario 2 – Exportar a CSV**
- **Dado** que existen productos en la tabla
- **Cuando** el usuario hace clic en "Exportar CSV"
- **Entonces** se descarga un archivo `.csv` con codificación UTF-8 BOM
- **Y** la primera fila contiene los encabezados: `Código,Nombre,Fecha Creación,Estado,Descripción`

**Escenario 3 – Exportar a Excel**
- **Dado** que existen productos en la tabla
- **Cuando** el usuario hace clic en "Exportar Excel"
- **Entonces** se descarga un archivo `.xlsx` que abre correctamente en Excel
- **Y** los encabezados están en negrita y las columnas tienen ancho automático

**Escenario 4 – Exportar con filtros activos**
- **Dado** que el usuario ha aplicado un filtro (ej: solo productos "activos")
- **Cuando** exporta en cualquier formato
- **Entonces** el archivo exportado solo contiene los productos filtrados, no todos

**Escenario 5 – Exportar tabla vacía**
- **Dado** que no existen productos (o el filtro no arroja resultados)
- **Cuando** el usuario intenta exportar
- **Entonces** el sistema muestra el mensaje *"No hay datos para exportar"* y no genera el archivo

### Definición de Done (DoD)
- [ ] Botones de exportación visibles en la barra de herramientas de la tabla
- [ ] Generación de PDF probada en Chrome, Firefox y Edge
- [ ] Archivo CSV abre correctamente en Excel sin caracteres corruptos
- [ ] Archivo XLSX validado en Excel 2019+ y LibreOffice 7+
- [ ] Prueba funcional de todos los escenarios

---

## HU-003 – Cambiar estado de un producto

**Como** operador de inventario,  
**quiero** poder cambiar el estado de un producto entre activo e inactivo,  
**para** controlar qué productos están disponibles sin necesidad de eliminarlos del sistema.

### Información general

| Campo        | Valor |
|--------------|-------|
| **ID**       | HU-003 |
| **Épica**    | Gestión de Productos |
| **Prioridad** | Alta |
| **Puntos de historia** | 2 |
| **Sprint**   | 1 |

### Criterios de aceptación

**Escenario 1 – Desactivar un producto activo**
- **Dado** que existe un producto con estado "Activo"
- **Cuando** el usuario abre el modal de edición y cambia el estado a "Inactivo" y guarda
- **Entonces** el producto aparece con la etiqueta "Inactivo" (color rojo) en la tabla
- **Y** el sistema muestra *"Producto actualizado exitosamente"*

**Escenario 2 – Reactivar un producto inactivo**
- **Dado** que existe un producto con estado "Inactivo"
- **Cuando** el usuario lo edita y cambia el estado a "Activo" y guarda
- **Entonces** el producto aparece con etiqueta "Activo" (color verde) en la tabla

**Escenario 3 – Filtrar por estado**
- **Dado** que existen productos activos e inactivos en la tabla
- **Cuando** el usuario selecciona el filtro "Inactivo" en el dropdown de estado
- **Entonces** la tabla muestra únicamente los productos con estado inactivo
- **Y** el contador de registros se actualiza acordemente

**Escenario 4 – Toggle rápido desde la tabla**
- **Dado** que la tabla muestra un producto activo
- **Cuando** el usuario hace clic en el toggle/switch de estado directamente en la fila
- **Entonces** el sistema solicita confirmación: *"¿Desea cambiar el estado de este producto?"*
- **Y** al confirmar, el estado cambia sin necesidad de abrir el modal completo

### Definición de Done (DoD)
- [ ] El campo Estado es un dropdown con opciones "Activo" / "Inactivo" en el formulario
- [ ] La etiqueta de estado en la tabla usa colores diferenciados (verde/rojo)
- [ ] El filtro por estado en la tabla funciona correctamente
- [ ] El cambio de estado se refleja en tiempo real sin recargar la página completa

---

## HU-004 – Eliminar un producto del inventario

**Como** administrador,  
**quiero** poder eliminar productos del inventario con una confirmación previa,  
**para** evitar eliminaciones accidentales que afecten el catálogo.

### Información general

| Campo        | Valor |
|--------------|-------|
| **ID**       | HU-004 |
| **Épica**    | Gestión de Productos |
| **Prioridad** | Alta |
| **Puntos de historia** | 2 |
| **Sprint**   | 1 |

### Criterios de aceptación

**Escenario 1 – Eliminación confirmada**
- **Dado** que el usuario visualiza la tabla de productos
- **Cuando** hace clic en el ícono de eliminar de un producto y confirma el diálogo
- **Entonces** el producto desaparece de la tabla y el sistema muestra *"Producto eliminado exitosamente"*

**Escenario 2 – Eliminación cancelada**
- **Dado** que el usuario hace clic en eliminar
- **Cuando** aparece el diálogo de confirmación y el usuario hace clic en "Cancelar"
- **Entonces** el sistema cierra el diálogo y el producto permanece en la tabla sin cambios

**Escenario 3 – Eliminación de producto inexistente (concurrencia)**
- **Dado** que dos usuarios tienen la tabla abierta simultáneamente
- **Cuando** el usuario A elimina un producto y el usuario B también intenta eliminarlo
- **Entonces** el sistema muestra al usuario B: *"El producto ya no existe o fue eliminado por otro usuario"*

### Definición de Done (DoD)
- [ ] Diálogo de confirmación implementado
- [ ] Eliminación lógica implementada (campo `deleted_at` en BD)
- [ ] El registro eliminado no aparece en consultas normales
- [ ] Prueba de regresión para verificar que el producto no reaparece tras eliminar

---

## HU-005 – Buscar y filtrar productos

**Como** usuario del sistema,  
**quiero** buscar productos por nombre o código y filtrar por estado,  
**para** encontrar rápidamente el producto que necesito sin navegar por toda la lista.

### Información general

| Campo        | Valor |
|--------------|-------|
| **ID**       | HU-005 |
| **Épica**    | Gestión de Productos |
| **Prioridad** | Media |
| **Puntos de historia** | 3 |
| **Sprint**   | 2 |

### Criterios de aceptación

**Escenario 1 – Búsqueda por nombre**
- **Dado** que el usuario escribe en el campo de búsqueda
- **Cuando** ingresa al menos 2 caracteres
- **Entonces** la tabla se filtra en tiempo real mostrando solo los productos cuyo nombre contiene el texto buscado (búsqueda insensible a mayúsculas)

**Escenario 2 – Sin resultados**
- **Dado** que el usuario busca un texto que no coincide con ningún producto
- **Cuando** la búsqueda no arroja resultados
- **Entonces** la tabla muestra el mensaje: *"No se encontraron productos que coincidan con la búsqueda"*

**Escenario 3 – Limpiar búsqueda**
- **Dado** que hay un filtro activo
- **Cuando** el usuario borra el texto del campo de búsqueda o hace clic en el ícono "X"
- **Entonces** la tabla vuelve a mostrar todos los productos

### Definición de Done (DoD)
- [ ] Campo de búsqueda con debounce de 300ms implementado
- [ ] Búsqueda funciona sobre Código, Nombre y Descripción
- [ ] Integración con exportación (exporta solo los resultados filtrados)
