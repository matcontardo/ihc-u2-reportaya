# Bitácora del proyecto

Registro de avances y decisiones de los trabajos de las Unidades 2 y 3. Cada entrada se relaciona con los commits e issues del repositorio.

| Etapa | Avance | Decisiones / pendientes |
|---|---|---|
| 1. Requisitos | Definimos el problema, las proto-personas (Rosa, Juan y Carla), el contexto de uso, la tarea principal y 12 requisitos. | Pendiente: validar con la planta qué dispositivo se usaría (celular o tablet por línea). |
| 2. Alternativas | Bocetos de 3 alternativas (formulario, asistente con QR y chatbot) y tabla comparativa. | Se elige la B. Del chatbot se rescatan las respuestas rápidas y del formulario la pantalla de revisión. |
| 3-5. Conceptualización | Modelo conceptual con diagrama, metáfora (asistente + delivery) y tabla de tipos de interacción. | Se usan solo 4 estados visibles para el operario. |
| 6. AI y flujo | Mapa de contenidos, tabla de etiquetas y diagrama de flujo con caminos alternativos y error. | El perfil queda fuera del prototipo por no ser parte de la tarea principal. |
| 7. Visual / emocional | Paleta, tipografía, tamaños táctiles y niveles visceral, conductual y reflexivo. | Botones de mínimo 60 px por el uso con guantes. |
| 8. Prototipo | Bocetos v1 en baja fidelidad y prototipo navegable v2 en HTML con 13 pantallas y capturas. | Próximo paso: prueba con 3 a 5 operarios. |
| 9. Entrega | README, resumen, informe Word y release `v1.0-entrega-u2`. | Revisión final de todos los integrantes. |

## Unidad 3: evaluación e iteración

| Etapa | Avance | Decisiones / pendientes |
|---|---|---|
| 1. Planificación | Objetivo, 5 preguntas, método mixto, perfil de 5 operarios, 3 tareas, métricas y metas. Guion, consentimiento y hoja de registro. | Piloto con un compañero de TI: se reescribe el escenario de la T2 porque entregaba la respuesta. |
| 2. Heurística | Evaluación independiente de ambos integrantes con las 10 heurísticas: 12 hallazgos. | HE-07 invalida la T2: se corrige en `prototipo/v2.1-prueba/` antes de las sesiones. |
| 3. Prueba | 5 sesiones moderadas con la v2.1 (datos simulados, acordado en clase). Bitácora con 10 hallazgos. | Los hallazgos más graves (UT-01 y UT-02) no habían salido en la heurística. |
| 4. Métricas | Script `calculo_metricas.py`: éxito 86,7 %, T2 60 %, SUS 76,0. | Se usa IC de Wald ajustado por el n pequeño. |
| 5. Accesibilidad | axe-core, contraste, teclado y árbol de accesibilidad: 10 hallazgos. | Texto cumple AA; el plan B no se puede usar con teclado (nivel A). |
| 6-7. Análisis y priorización | Diagrama de afinidad (8 temas) y matriz severidad × frecuencia con 11 problemas ordenados. | Se atienden 1-7 y 10 en la v3; 8, 9 y 11 quedan en backlog. |
| 8. Rediseño | Prototipo v3 con cambios C1 a C7 y capturas antes/después. axe-core 92 → 0. | Pendiente: repetir la prueba con la v3. El paso 3 quedó más largo (revisar). |
| 9. Entrega | Informe U3 (Word y PDF), README y etiqueta `v2.0-entrega-u3`. | Revisión final de ambos integrantes. |

