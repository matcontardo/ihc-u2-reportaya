# 5. Evaluación de accesibilidad

Referencia: WCAG 2.2 nivel AA. Técnicas: axe-core 4.14.1 (automatizada), cálculo de contraste WCAG (automatizada), navegación solo con teclado (manual) y revisión del árbol de accesibilidad de Chrome (manual).

| ID | Técnica | Hallazgo | Criterio WCAG 2.2 | Severidad |
|---|---|---|---|---|
| AC-01 | Teclado | Los ítems de la lista de máquinas son <div> con onclick: no reciben foco ni se activan con Enter. El camino sin QR no se puede completar con teclado. | 2.1.1 Teclado (A) | 3 |
| AC-02 | Teclado | Tampoco son alcanzables la zona de la cámara, "Agregar foto", el audio (solo responde a mantener presionado), los reportes de "Mis reportes" y la notificación. | 2.1.1 Teclado (A) | 3 |
| AC-03 | Teclado (foco) | Al cambiar de pantalla el foco queda en un elemento oculto y vuelve al inicio del documento; la nueva pantalla no se anuncia. | 2.4.3 Orden del foco (A) | 2 |
| AC-04 | Árbol de accesibilidad | La opción elegida en los pasos 2 y 3 solo se marca con color y borde; no expone su estado (aria-pressed), así que un lector de pantalla no dice cuál está seleccionada. | 4.1.2 Nombre, función, valor (A) | 2 |
| AC-05 | Árbol de accesibilidad | Los mensajes de error aparecen sin role="alert" ni región viva, por lo que el lector de pantalla no los anuncia. | 4.1.3 Mensajes de estado (AA) | 2 |
| AC-06 | Árbol de accesibilidad | Los emojis forman parte del nombre de los botones (se leería "enchufe eléctrico, No enciende"). | 1.1.1 Contenido no textual (A) | 1 |
| AC-07 | Automatizada (axe-core) | Sin errores de contraste. Dos reglas de buenas prácticas: sin región principal <main> (13 de 13 pantallas) y 79 elementos fuera de regiones. | 1.3.1 Info. y relaciones (A), buena práctica | 1 |
| AC-08 | Contraste (cálculo WCAG) | (Cumple) Las 13 combinaciones de texto superan 4,5:1. La más baja es 5,28:1 (chips amarillo y verde). | 1.4.3 Contraste mínimo (AA) | 0 |
| AC-09 | Contraste (cálculo WCAG) | Borde de opciones no elegidas 1,66:1, segmentos pendientes de la barra de pasos 1,50:1 y franja amarilla de gravedad 2,45:1, bajo el mínimo de 3:1. Se mitiga porque cada opción tiene texto e ícono. | 1.4.11 Contraste no textual (AA) | 1 |
| AC-10 | Medición de objetivos | "Cambiar" mide 56 × 18 px y "← Volver" 87 × 36 px. Cumplen WCAG 2.5.8 (el primero por la excepción de enlace en línea), pero no los 48 px de nuestro requisito R2. | 2.5.8 Tamaño del objetivo (AA) | 1 |

## Archivos

| Archivo | Contenido |
|---|---|
| [contraste.py](contraste.py) / [contraste.csv](contraste.csv) | Cálculo de las 23 razones de contraste |
| [axe_y_teclado.py](axe_y_teclado.py) | Ejecuta axe-core en las 13 pantallas y recorre el flujo con teclado (Playwright) |
| [resultados-axe.json](resultados-axe.json) | Resultados de axe-core para v2 y v3 |
| [prueba-teclado.md](prueba-teclado.md) | Registro del recorrido con teclado en v2 y v3 |
