# Recorrido solo con teclado (Tab, Mayús+Tab, Enter)

## v2 (prototipo de la Unidad 2)

| Pantalla | Elementos que reciben foco | Problema |
|---|---|---|
| Inicio | Reportar una falla → Mis reportes | La tarjeta "Último reporte" no es interactiva |
| Escanear | Volver → Simular lectura del QR → No encuentro el código | La zona de la cámara (div) no recibe foco |
| Elegir máquina | Volver → Ver otras líneas | **Ninguna máquina recibe foco (AC-01)**: no se puede continuar la T2 |
| Paso 2 y 3 | Volver → 6 opciones / 3 opciones → botón | La opción elegida no informa su estado (AC-04) |
| Paso 3 | — | "Agregar foto" y el audio no reciben foco; el audio solo responde a mantener presionado (AC-02) |
| Mis reportes | Volver → Simular aviso | Los reportes no reciben foco (AC-02) |
| Cambio de pantalla | — | Tras Enter, el foco queda en el botón oculto y vuelve al inicio del documento (AC-03) |

## v3 (iteración)

Registro generado por `axe_y_teclado.py`:

```
Tab -> BUTTON | 📷 Reportar una falla
Enter -> H1 | Escanear máquina
Tab -> BUTTON | (Prototipo) Simular lectura del QR
Tab -> BUTTON | 📋 Elegir la máquina de una lista
Enter -> H1 | Elegir máquina
Tab -> BUTTON | 🛞 Cinta de entrada Inicio de la línea, 
Enter -> H2 | ¿Es esta la máquina?
Tab -> BUTTON | Sí, es esta
Enter -> H2 | ¿Qué le pasa?
Tab -> BUTTON | 🔌 No enciende
Tab -> BUTTON | 🔊 Ruido extraño
Enter -> BUTTON | 🔊 Ruido extraño
```

Resultado: el camino sin QR se completa con teclado, el foco pasa al título de cada pantalla nueva y la opción elegida informa `aria-pressed="true"`.
