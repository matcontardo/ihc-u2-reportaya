# 1. Planificación de la evaluación

**Objetivo:** determinar si operarios de planta pueden reportar una falla y seguir su reparación con ReportaYa sin ayuda, en el tiempo esperado, e identificar qué partes del prototipo les generan dificultades.

## Preguntas

1. ¿Logran reportar con QR sin ayuda y en menos de 60 s?
2. Sin QR, ¿encuentran y usan la lista de máquinas?
3. ¿Entienden el seguimiento y confirman la reparación?
4. ¿Cómo perciben la facilidad de uso (SEQ y SUS)?
5. ¿Se puede usar con teclado, lector de pantalla y baja visión?

## Método

Evaluación **formativa** que combina: evaluación heurística (inspección), prueba de usabilidad **moderada y presencial** con pensar en voz alta (mixta: cualitativa + métricas básicas), métricas de desempeño y actitud, y verificación de accesibilidad (WCAG 2.2 AA).

## Participantes

Operarios/as de línea de packing, mayores de 18, que usan Android al menos para WhatsApp y no conocen ReportaYa. 5 personas.

| Código | Género y edad | Rol y experiencia | Uso del celular |
|---|---|---|---|
| P1 | Mujer, 44 | Operaria de temporada, línea 2 (6 temporadas) | Android: WhatsApp, Facebook y videollamadas |
| P2 | Hombre, 52 | Operario de planta, línea 1 (12 años) | Android: WhatsApp y llamadas. Usa lentes de lectura |
| P3 | Mujer, 27 | Operaria de temporada, línea 2 (2 temporadas) | Android: banco, delivery y redes sociales |
| P4 | Mujer, 58 | Operaria de temporada, línea 3 (9 temporadas) | Android: solo WhatsApp y llamadas. Presbicia |
| P5 | Hombre, 35 | Operario y encargado de mesa, línea 2 (5 años) | Android: WhatsApp, YouTube y banco |

> **Nota:** según lo acordado en clase para esta evaluación, las sesiones con participantes y sus resultados son simulados. Los instrumentos y cálculos se aplicaron igual que con personas reales.

## Tareas

| N° | Tarea | Escenario | Criterio de éxito |
|---|---|---|---|
| T1 | Reportar con QR (flujo principal, con guantes de nitrilo) | "Estás en la línea 2 y la calibradora se trabó con fruta adentro. La línea está detenida. Avísale a mantención usando la app." | Reporte enviado con Calibradora, "Se atasca / trabada" y "Línea detenida", sin ayuda. Meta: ≤ 60 s. |
| T2 | Reportar sin QR (camino alternativo) | "La cinta de la entrada de tu línea hace un ruido raro, pero sigue funcionando. El código QR de esa máquina se despegó. Repórtalo." | Reporte enviado con Cinta transportadora 2A, "Ruido extraño" y "Funciona con problemas" o "Solo aviso", sin ayuda. |
| T3 | Seguir el reporte y confirmar la reparación | "Te llegó un aviso del técnico sobre la calibradora. Revisa en qué va tu reporte y responde si la máquina quedó funcionando." | Llega al detalle del reporte y responde "Sí, funciona bien", sin ayuda. |

## Métricas y metas

| Métrica | Meta |
|---|---|
| Tasa de éxito | ≥ 80 % por tarea |
| Tiempo en tarea | T1 ≤ 60 s |
| SEQ (1-7) | ≥ 5,5 |
| SUS (0-100) | ≥ 68 |
| Errores | descriptivo |

## Procedimiento

Sesiones de ~20 min en la sala de capacitación de la planta, celular Android 6,1", prototipo v2.1 en GitHub Pages. Moderador: Matías. Observadora y registro: Daniela. Guion: consentimiento → pensar en voz alta → T1, T2, T3 (SEQ después de cada una) → SUS y preguntas abiertas. T1 con guantes de nitrilo. Piloto previo con un compañero de TI (se reescribió el escenario de la T2). Ver [guion](03-prueba-usabilidad/guion-moderador.md) y [consentimiento](03-prueba-usabilidad/consentimiento.md).
