# 2. Evaluación heurística (Nielsen, 1994)

Dos evaluadores (M = Matías, D = Daniela) revisaron por separado las 13 pantallas del prototipo v2 recorriendo las tareas T1 a T3. Luego se unieron las listas y se promedió la severidad (redondeando hacia arriba los empates).

Escala: 0 no es problema · 1 cosmético · 2 menor · 3 mayor · 4 catastrófico.

| ID | Heurística | Pantalla | Hallazgo | M | D | Final |
|---|---|---|---|---|---|---|
| HE-01 | H1 Visibilidad del estado del sistema | Paso 3 | Al entrar al paso 3 la barra de avance ya muestra los tres segmentos llenos, como si el reporte estuviera terminado. No se distingue el paso actual de los completados. | 1 | 1 | 1 |
| HE-02 | H2 Correspondencia con el mundo real | Pasos 2 y 3 | Algunos íconos no representan su significado: ⛔ ("prohibido") para "Se atasca / trabada" y 📝 (nota) para "Solo aviso". | 1 | 1 | 1 |
| HE-03 | H3 Control y libertad del usuario | Revisar y asistente | En la revisión solo la máquina tiene "Cambiar"; para corregir el problema o la gravedad hay que retroceder con "Volver". Tampoco hay forma de cancelar el reporte a mitad del asistente. | 2 | 2 | 2 |
| HE-04 | H4 Consistencia y estándares | Paso 1 y lista | "← Volver" del paso 1 siempre lleva a Escanear, aunque la persona haya llegado desde la lista de máquinas. | 2 | 1 | 2 |
| HE-05 | H4 Consistencia y estándares | Paso 3 y Revisar | Foto y audio se ven como recuadros punteados (no como botones) y "Cambiar" es un enlace azul de 56 × 18 px, distinto al resto de los botones. | 2 | 2 | 2 |
| HE-06 | H5 Prevención de errores | Paso 3 | "Mantén para grabar audio": un toque breve deja agregado un audio de 0:06 aunque la persona no haya hablado. La foto y el audio no se pueden revisar ni quitar. | 2 | 2 | 2 |
| HE-07 | H1 Visibilidad / H5 Prevención de errores | Lista → Paso 1 | Elija la máquina que elija en la lista, el paso 1 y la revisión muestran siempre "Calibradora". Se podría enviar el reporte de una máquina equivocada. | 4 | 3 | 4 |
| HE-08 | H6 Reconocer antes que recordar | Pasos 2 y 3 | Los pasos 2 y 3 no muestran qué máquina se está reportando. Si el operario se interrumpe (ruido, supervisor), debe volver atrás para recordarlo. | 1 | 1 | 1 |
| HE-09 | H7 Flexibilidad y eficiencia de uso | Inicio | La tarjeta "Último reporte" parece tocable, pero no hace nada. No hay acceso directo al seguimiento desde el inicio. | 2 | 1 | 2 |
| HE-10 | H8 Diseño estético y minimalista | Paso 3 | El paso 3 mezcla dos decisiones (gravedad y adjuntos opcionales), lo que rompe la regla de "una decisión por pantalla" que definimos en la Unidad 2. | 1 | 1 | 1 |
| HE-11 | H9 Reconocer y recuperarse de errores | Reporte reabierto | El campo "¿Qué sigue pasando?" no tiene botón para enviarlo; al tocar "Volver al inicio" el texto se pierde sin aviso. | 3 | 3 | 3 |
| HE-12 | H10 Ayuda y documentación | Paso 2 | "Otro problema" no pide ninguna descripción ni sugiere agregar foto o audio, así que el técnico recibiría "Otro" sin información útil. | 3 | 2 | 3 |

**Síntesis:** 12 hallazgos que cubren las 10 heurísticas: 1 catastrófico (HE-07), 2 mayores (HE-11, HE-12), 5 menores y 4 cosméticos.

**HE-07** invalidaba la tarea T2 (el paso 1 siempre mostraba "Calibradora"), por lo que se corrigió antes de la prueba en [`prototipo/v2.1-prueba/`](../prototipo/v2.1-prueba/). Los demás se dejaron sin corregir para comprobarlos con usuarios.
