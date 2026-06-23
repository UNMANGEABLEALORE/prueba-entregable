# Casos de Prueba – Módulo de Gestión de Inventarios

**Técnica:** Caja Negra + Análisis de Valor Límite (AVL) + Partición de Equivalencia  
**Proyecto:** Sistema de Gestión de Inventarios  
**Versión:** 1.0 | **Fecha:** 23/06/2026  

---

## Resumen de cobertura

| Módulo | # Casos | Técnica principal |
|--------|---------|-------------------|
| Campo Código | 12 | AVL + Partición Equivalencia |
| Campo Nombre | 10 | AVL + Partición Equivalencia |
| Campo Descripción | 8 | AVL + Partición Equivalencia |
| Campo Estado | 5 | Partición Equivalencia |
| Crear producto | 8 | Caja Negra funcional |
| Editar producto | 6 | Caja Negra funcional |
| Eliminar producto | 5 | Caja Negra funcional |
| Exportar PDF/CSV/Excel | 9 | Caja Negra funcional |
| Búsqueda y filtrado | 6 | Caja Negra funcional |
| **TOTAL** | **69** | |

---

## 1. Análisis de Valor Límite – Campo CÓDIGO

**Regla:** Máximo 20 caracteres alfanuméricos. Obligatorio. Único.

| Clase de Equivalencia | Rango | Representativa |
|-----------------------|-------|----------------|
| Inválida (vacío) | 0 | `""` |
| Válida | 1 – 20 | `"A"`, `"PROD-001"`, `"12345678901234567890"` |
| Inválida (excede) | ≥ 21 | `"123456789012345678901"` |

### Valores de prueba (AVL)

| CP-ID | Entrada | Long. | Tipo | Resultado Esperado |
|-------|---------|-------|------|--------------------|
| CP-001 | `""` | 0 | Vacío | ❌ Error: "El código es obligatorio" |
| CP-002 | `"A"` | 1 | Límite inferior válido | ✅ Acepta |
| CP-003 | `"AB"` | 2 | Dentro del rango | ✅ Acepta |
| CP-004 | `"12345678901234567890"` | 20 | Límite superior válido | ✅ Acepta |
| CP-005 | `"123456789012345678901"` | 21 | Límite superior inválido | ❌ Error: "Máximo 20 caracteres" |
| CP-006 | `"ABCDEFGHIJ1234567890X"` | 21 | Por encima del límite | ❌ Error: "Máximo 20 caracteres" |
| CP-007 | `"PROD-001"` | 8 | Caracteres válidos con guion | ✅ Acepta |
| CP-008 | `"PROD 001"` | 8 | Contiene espacio | ❌ Error: "Solo alfanuméricos" |
| CP-009 | `"PROD@001"` | 8 | Carácter especial @ | ❌ Error: "Solo alfanuméricos" |
| CP-010 | Código ya registrado | 8 | Duplicado | ❌ Error: "El código ya existe" |
| CP-011 | `"prod001"` | 7 | Minúsculas | ✅ Acepta (case sensitive config) |
| CP-012 | `null` | — | Nulo (inyección) | ❌ Error de validación |

---

## 2. Análisis de Valor Límite – Campo NOMBRE

**Regla:** Máximo 150 caracteres alfanuméricos. Obligatorio.

| CP-ID | Entrada | Long. | Resultado Esperado |
|-------|---------|-------|--------------------|
| CP-013 | `""` | 0 | ❌ Error: "El nombre es obligatorio" |
| CP-014 | `"A"` | 1 | ✅ Acepta |
| CP-015 | `"Laptop Dell"` | 11 | ✅ Acepta |
| CP-016 | 149 caracteres | 149 | ✅ Acepta |
| CP-017 | 150 caracteres exactos | 150 | ✅ Acepta (límite válido) |
| CP-018 | 151 caracteres | 151 | ❌ Error: "Máximo 150 caracteres" |
| CP-019 | 200 caracteres | 200 | ❌ Error: "Máximo 150 caracteres" |
| CP-020 | `"   "` (solo espacios) | 3 | ❌ Error: "El nombre es obligatorio" (trim) |
| CP-021 | `"<script>alert(1)</script>"` | 26 | ❌ Sanitizado / rechazado (XSS) |
| CP-022 | Nombre con caracteres UTF-8: `"Máquina Ñoña"` | 13 | ✅ Acepta |

---

## 3. Análisis de Valor Límite – Campo DESCRIPCIÓN

**Regla:** Máximo 500 caracteres. Campo opcional.

| CP-ID | Entrada | Long. | Resultado Esperado |
|-------|---------|-------|--------------------|
| CP-023 | `""` (vacío) | 0 | ✅ Acepta (es opcional) |
| CP-024 | `"Buena calidad"` | 13 | ✅ Acepta |
| CP-025 | 499 caracteres | 499 | ✅ Acepta |
| CP-026 | 500 caracteres exactos | 500 | ✅ Acepta (límite válido) |
| CP-027 | 501 caracteres | 501 | ❌ Error: "Máximo 500 caracteres" |
| CP-028 | 1000 caracteres | 1000 | ❌ Error: "Máximo 500 caracteres" |
| CP-029 | `null` | — | ✅ Acepta (guarda NULL en BD) |
| CP-030 | Texto con saltos de línea | 50 | ✅ Acepta (formatea correctamente) |

---

## 4. Análisis – Campo ESTADO

**Regla:** Obligatorio. Valores válidos: `activo` / `inactivo`.

| CP-ID | Entrada | Resultado Esperado |
|-------|---------|--------------------|
| CP-031 | Sin selección (vacío) | ❌ Error: "Seleccione un estado" |
| CP-032 | `"activo"` | ✅ Acepta |
| CP-033 | `"inactivo"` | ✅ Acepta |
| CP-034 | `"ACTIVO"` (mayúsculas via API) | ❌ Rechazado o normalizado |
| CP-035 | `"pendiente"` (valor inventado) | ❌ Error de validación |

---

## 5. Casos de Prueba Funcionales – CREAR Producto

| CP-ID | Caso de Prueba | Precondición | Pasos | Datos de Entrada | Resultado Esperado | Prioridad |
|-------|----------------|--------------|-------|-----------------|-------------------|-----------|
| CP-036 | Crear producto con todos los campos válidos | Usuario autenticado | 1. Abrir modal "Nuevo Producto". 2. Completar todos los campos. 3. Clic en "Guardar". | Código: `PROD-001`, Nombre: `Laptop Dell`, Estado: `Activo`, Descripción: `Equipo de cómputo` | ✅ Producto creado. Mensaje: "Producto creado exitosamente". Aparece en tabla. | Alta |
| CP-037 | Crear producto sin descripción (campo opcional) | Usuario autenticado | 1. Abrir modal. 2. Completar Código, Nombre, Estado. 3. Dejar Descripción vacía. 4. Guardar. | Código: `PROD-002`, Nombre: `Mouse`, Estado: `Inactivo` | ✅ Producto creado con descripción vacía. | Alta |
| CP-038 | Crear con código duplicado | Existe "PROD-001" | Intentar crear otro con Código: `PROD-001` | Código: `PROD-001` | ❌ Error: "El código ya existe en el sistema". No se guarda. | Alta |
| CP-039 | Crear con todos los campos vacíos | Usuario autenticado | Abrir modal y clic en "Guardar" sin datos | (vacío) | ❌ 3 mensajes de error (Código, Nombre, Estado). No se cierra el modal. | Alta |
| CP-040 | Fecha de creación asignada automáticamente | Usuario autenticado | Crear producto válido | Cualquier dato válido | ✅ La fecha registrada corresponde a la fecha/hora del servidor. El usuario no puede modificarla. | Alta |
| CP-041 | Código con 20 caracteres exactos | Usuario autenticado | Ingresar código de longitud 20 | Código: `12345678901234567890` | ✅ Acepta y guarda. | Alta |
| CP-042 | Código con 21 caracteres | Usuario autenticado | Ingresar código de longitud 21 | Código: `123456789012345678901` | ❌ Error: "Máximo 20 caracteres". | Alta |
| CP-043 | Cancelar creación | Usuario autenticado | 1. Abrir modal. 2. Completar datos. 3. Clic en "Cancelar". | Datos parciales | ✅ Modal se cierra. No se guarda ningún dato. Tabla sin cambios. | Media |

---

## 6. Casos de Prueba Funcionales – EDITAR Producto

| CP-ID | Caso de Prueba | Precondición | Pasos | Resultado Esperado | Prioridad |
|-------|----------------|--------------|-------|--------------------|-----------|
| CP-044 | Editar nombre del producto | Existe "PROD-001" | 1. Clic en editar. 2. Cambiar nombre. 3. Guardar. | ✅ Nombre actualizado en tabla. Mensaje de éxito. | Alta |
| CP-045 | Campo Código deshabilitado en edición | Existe producto | Abrir modal edición | ✅ Campo Código visible pero deshabilitado (no editable). | Alta |
| CP-046 | Fecha de creación inmutable en edición | Existe producto | Abrir modal edición | ✅ Fecha de creación no aparece como campo editable. | Alta |
| CP-047 | Cambiar estado de Activo a Inactivo | Producto activo | Editar → Estado: Inactivo → Guardar | ✅ Etiqueta en tabla cambia a "Inactivo" (rojo). | Alta |
| CP-048 | Editar descripción a más de 500 caracteres | Existe producto | Ingresar 501 caracteres en descripción | ❌ Error: "Máximo 500 caracteres". No guarda. | Alta |
| CP-049 | Cancelar edición | Existe producto | Abrir edición, modificar, cancelar | ✅ Datos originales sin cambios en tabla. | Media |

---

## 7. Casos de Prueba Funcionales – ELIMINAR Producto

| CP-ID | Caso de Prueba | Precondición | Pasos | Resultado Esperado | Prioridad |
|-------|----------------|--------------|-------|--------------------|-----------|
| CP-050 | Eliminar producto confirmando | Existe producto | 1. Clic eliminar. 2. Confirmar diálogo. | ✅ Producto desaparece de tabla. Mensaje: "Producto eliminado exitosamente". | Alta |
| CP-051 | Cancelar eliminación | Existe producto | 1. Clic eliminar. 2. Cancelar diálogo. | ✅ Producto permanece en tabla. Sin cambios. | Alta |
| CP-052 | Eliminación lógica en BD | Existe producto | Eliminar y verificar BD | ✅ Registro en BD tiene `deleted_at` con fecha/hora. No se borra físicamente. | Alta |
| CP-053 | Producto eliminado no aparece en tabla | Producto eliminado | Recargar módulo | ✅ Producto no aparece en listado principal. | Alta |
| CP-054 | Diálogo siempre visible | Usuario intenta eliminar | Clic en ícono eliminar | ✅ Siempre aparece el diálogo de confirmación. Nunca se elimina sin confirmar. | Alta |

---

## 8. Casos de Prueba – EXPORTACIÓN

| CP-ID | Caso de Prueba | Resultado Esperado | Prioridad |
|-------|----------------|--------------------|-----------|
| CP-055 | Exportar PDF con datos | Descarga archivo `inventario_YYYY-MM-DD.pdf` con tabla de 5 columnas. | Media |
| CP-056 | Exportar PDF sin datos | Mensaje: "No hay datos para exportar". Sin descarga. | Media |
| CP-057 | Exportar CSV con datos | Descarga `.csv` UTF-8 BOM. Primera fila = encabezados. Datos sin caracteres corruptos. | Media |
| CP-058 | Exportar CSV con filtro activo | El CSV contiene solo los registros filtrados. | Media |
| CP-059 | Exportar Excel con datos | Descarga `.xlsx` que abre en Excel. Encabezados en negrita. | Media |
| CP-060 | Verificar nombre archivo exportación | El nombre incluye fecha actual. Ej: `inventario_2026-06-23.pdf` | Baja |
| CP-061 | Exportar con 1000+ registros | El archivo se genera en ≤ 5 segundos. | Media |
| CP-062 | Exportar CSV: campos con comas | Los campos que contienen comas están encerrados en comillas dobles. | Media |
| CP-063 | Exportar Excel abre en LibreOffice | El archivo `.xlsx` se abre sin errores en LibreOffice 7+. | Baja |

---

## 9. Casos de Prueba – BÚSQUEDA Y FILTRADO

| CP-ID | Caso de Prueba | Entrada | Resultado Esperado | Prioridad |
|-------|----------------|---------|---------------------|-----------|
| CP-064 | Buscar por texto existente | `"Laptop"` | Tabla muestra solo productos con "laptop" en nombre/código/descripción. | Media |
| CP-065 | Buscar texto inexistente | `"XYZNOTEXIST"` | Tabla muestra mensaje "No se encontraron productos". | Media |
| CP-066 | Búsqueda insensible a mayúsculas | `"laptop"` vs `"LAPTOP"` | Ambas muestran los mismos resultados. | Media |
| CP-067 | Filtrar por estado "Activo" | Estado = Activo | Solo aparecen productos activos. | Media |
| CP-068 | Filtrar por estado "Inactivo" | Estado = Inactivo | Solo aparecen productos inactivos. | Media |
| CP-069 | Limpiar búsqueda | Clic en X del campo search | Tabla vuelve a mostrar todos los registros. | Media |

---

## Matriz de Trazabilidad

| Caso de Prueba | Requisito / HU |
|----------------|---------------|
| CP-001 al CP-012 | RF-008, HU-001 (Escenarios 4, 5, 7) |
| CP-013 al CP-022 | RF-008, HU-001 (Escenarios 5, 7) |
| CP-023 al CP-030 | RF-008, HU-001 (Escenario 6) |
| CP-031 al CP-035 | RF-008, HU-003 |
| CP-036 al CP-043 | RF-002, HU-001 |
| CP-044 al CP-049 | RF-003, HU-003 |
| CP-050 al CP-054 | RF-004, HU-004 |
| CP-055 al CP-063 | RF-005, RF-006, RF-007, HU-002 |
| CP-064 al CP-069 | RF-009, HU-005 |
