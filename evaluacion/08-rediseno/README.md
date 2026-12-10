# 8. Propuesta de rediseño e iteración

Los cambios están implementados en el prototipo **v3**: [`prototipo/v3-iteracion/`](../../prototipo/v3-iteracion/) · https://matcontardo.github.io/ihc-u2-reportaya/prototipo/v3-iteracion/

| N° | Hallazgo priorizado | Evidencia | Cambio propuesto | Justificación |
|---|---|---|---|---|
| C1 | 1. Plan B poco visible (UT-01) | 3 de 5 no vieron el enlace; P2 falló la T2; éxito T2 = 60 % y SEQ = 4,0. | El enlace pasa a ser un botón secundario de 60 px, "📋 Elegir la máquina de una lista", con la pregunta "¿El código está sucio, roto o no está?" justo debajo de la cámara. | Un botón tiene el mismo peso visual que las demás acciones (H4) y la pregunta nombra la situación real del operario (H2). Es el cambio de menor esfuerzo con mayor impacto. |
| C2 | 2. Lista con nombres técnicos (UT-02, UT-09) | P4 envió el reporte de la máquina equivocada: "le decimos la cinta de la entrada". | La lista se ordena desde el inicio al final de la línea y cada máquina muestra el nombre de planta ("Cinta de entrada"), su ubicación, el nombre técnico y el código. El paso 1 repite estos datos con letra más grande. | Retoma el requisito R1 de la Unidad 2 (el operario reconoce las máquinas por forma o ubicación). Reconocer es más fácil que recordar un código (H6). |
| C3 | 3. Audio sin querer (UT-04, HE-06, HE-05) | 2 de 5 agregaron un audio sin hablar y no lo pudieron quitar. | El audio se graba con "tocar para grabar / tocar para detener" y un contador. Foto y audio son botones normales y cada adjunto aparece con "Quitar". La revisión muestra los adjuntos. | Tocar es un gesto más simple que mantener presionado con guantes, evita el error (H5) y permite deshacerlo (H3). También resuelve el acceso por teclado del audio (AC-02). |
| C4 | 4. Corregir y cancelar (UT-05, HE-03, HE-04) | P1 y P5 usaron "Volver" dos veces para corregir. | Cada dato de la revisión tiene su botón "Cambiar" (48 px) que lleva al paso y vuelve directo a la revisión. El asistente agrega "✕ Cancelar" con una confirmación. | Da control y libertad (H3): corregir no obliga a rehacer el reporte y existe una salida clara. La confirmación evita perder el reporte por un toque accidental. |
| C5 | 6. "Último reporte" no tocable (UT-06, HE-09) | P2 tocó la tarjeta tres veces; P4: "No hace nada". | La tarjeta del inicio es un botón que lleva al seguimiento y muestra "Ver seguimiento ›". | Si algo parece tocable, debe responder (affordance). Además, es un atajo al seguimiento (H7), que fue lo mejor evaluado (UT-10). |
| C6 | 5. Duda en la gravedad (UT-03) | P5 dudó entre dos niveles; P2 cambió dos veces. | La pregunta cambia a "¿Se puede seguir trabajando en la línea?" con respuestas "No, la línea está detenida", "Sí, pero con problemas" y "Sí, normal. Es solo un aviso", cada una con un ejemplo. El ícono 📝 pasa a ℹ️. | La pregunta usa el criterio que el operario usa para decidir (si puede seguir trabajando) y los ejemplos resuelven el caso de borde observado (H2, H10). |
| C7 | 7 y 10. Accesibilidad (AC-01 a AC-07) | Plan B imposible con teclado; estados y errores no anunciados. | Lista, adjuntos, reportes y notificación pasan a ser <button>. Se agregan aria-pressed, role="alert" en los errores, emojis con aria-hidden, región <main> y el foco se mueve al título de cada pantalla. | Corrige incumplimientos de nivel A con poco código. Un sistema usable pero inaccesible excluye personas (Coronado García, 2024). |

## Antes y después

![C1 y C2](capturas/antes-despues-c1-c2.png)

![C3, C4 y C6](capturas/antes-despues-c3-c4.png)

![C5](capturas/antes-despues-c5.png)

## Verificación de la iteración

- axe-core: 92 incidencias (v2) → **0** (v3) en las 13 pantallas.
- Teclado: la T2 se completa solo con teclado (ver [prueba-teclado.md](../05-accesibilidad/prueba-teclado.md)).
- Costo detectado: el paso 3 quedó más largo y en pantallas pequeñas hay que desplazarse (empeora HE-10); se revisará en la próxima prueba.

## Próximos pasos

1. Repetir la prueba con 5 operarios nuevos, mismas tareas y metas (T2 ≥ 80 % de éxito y SEQ ≥ 5,5; T1 ≤ 60 s).
2. Backlog: botón para enviar el comentario al reabrir (HE-11), descripción opcional para "Otro problema" (HE-12) y bordes con contraste 3:1 (AC-09).
