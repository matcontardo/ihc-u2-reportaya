# 7. Priorización de hallazgos

**Criterio:** puntaje = severidad (1-4, Nielsen) × frecuencia (Alta = 3 o más de 5 → 3; Media = 2 de 5 → 2; Baja = 1 de 5 o solo inspección → 1).

**Desempates:** (1) incumple WCAG nivel A, (2) afecta al flujo principal T1, (3) menor esfuerzo.

![Matriz de priorización](matriz-priorizacion.png)

| Orden | Problema | Hallazgos | Sev. | Frec. | Puntaje | Esfuerzo | Versión |
|---|---|---|---|---|---|---|---|
| 1 | Plan B poco visible | UT-01 | 3 | Alta (3) | 9 | Bajo | v3 |
| 2 | Lista con nombres técnicos y sin ubicación | UT-02, UT-09 | 3 | Alta (3) | 9 | Medio | v3 |
| 3 | Audio agregado sin querer y sin opción de quitar | UT-04, HE-06, HE-05 | 2 | Media (2) | 4 | Bajo | v3 |
| 4 | Corregir desde la revisión y cancelar | UT-05, HE-03, HE-04 | 2 | Media (2) | 4 | Bajo | v3 |
| 5 | Duda en la pregunta de gravedad | UT-03, HE-02 | 2 | Media (2) | 4 | Bajo | v3 |
| 6 | "Último reporte" no tocable | UT-06, HE-09 | 2 | Media (2) | 4 | Bajo | v3 |
| 7 | Lista y adjuntos sin teclado | AC-01, AC-02 | 3 | Baja (1) | 3 | Bajo | v3 |
| 8 | Al reabrir se pierde el texto | HE-11 | 3 | Baja (1) | 3 | Bajo | Backlog |
| 9 | "Otro problema" sin descripción | HE-12, UT-08 | 3 | Baja (1) | 3 | Medio | Backlog |
| 10 | Estados, errores y foco para lector de pantalla | AC-03 a AC-07 | 2 | Baja (1) | 2 | Bajo | v3 (junto al 7) |
| 11 | Detalles visuales y de tamaño | HE-01, HE-08, HE-10, AC-09, AC-10, UT-07 | 1 | Baja (1) | 1 | Bajo | Backlog (salvo UT-07) |

Se atienden en la **v3** los problemas 1 a 7 y el 10 (se corrige en el mismo código que el 7). Quedan en **backlog** el 8, 9 y 11. La matriz se genera con `python matriz.py`.
