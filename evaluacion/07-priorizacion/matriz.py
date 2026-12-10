"""Genera la matriz de priorizacion (severidad x frecuencia) de ReportaYa - IHC U3."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# (orden de atencion, etiqueta corta, severidad 1-4, frecuencia 1=baja 2=media 3=alta)
PROBLEMAS = [
    (1, "Plan B poco visible", 3, 3), (2, "Lista por nombre técnico", 3, 3),
    (3, "Audio sin querer", 2, 2), (4, "Corregir desde revisión", 2, 2),
    (5, "Duda en gravedad", 2, 2), (6, "Último reporte no tocable", 2, 2),
    (7, "Lista sin teclado", 3, 1), (8, "Reabrir pierde texto", 3, 1),
    (9, "'Otro' sin descripción", 3, 1), (10, "Lector de pantalla", 2, 1),
    (11, "Detalles visuales", 1, 1),
]
# escala secuencial de un solo tono (verde) segun el puntaje severidad x frecuencia
RAMPA = {1: "#eef5f0", 2: "#d7eadc", 3: "#bcdcc5", 4: "#a3cfb0", 6: "#6fae84", 8: "#3f8c5c", 9: "#1f6f43", 12: "#154d2e"}
fig, ax = plt.subplots(figsize=(7.2, 5.0))
for s in range(1, 5):
    for f in range(1, 4):
        p = s * f
        ax.add_patch(Rectangle((f - 0.5, s - 0.5), 1, 1, facecolor=RAMPA[p], edgecolor="white", lw=3))
        ax.text(f + 0.44, s - 0.44, f"{p}", ha="right", va="bottom", fontsize=8, color="white" if p >= 6 else "#555555")
celdas = {}
for o, et, s, f in PROBLEMAS:
    celdas.setdefault((s, f), []).append(f"{o}. {et}")
for (s, f), lst in celdas.items():
    blanco = s * f >= 6
    ax.text(f, s + 0.05, "\n".join(lst), ha="center", va="center", fontsize=8.2, linespacing=1.35,
            color="white" if blanco else "#1c1c1c", fontweight="bold" if blanco else "normal")
ax.set_xlim(0.5, 3.5); ax.set_ylim(0.5, 4.5)
ax.set_xticks([1, 2, 3]); ax.set_xticklabels(["Baja\n(1 de 5 o solo inspección)", "Media\n(2 de 5)", "Alta\n(3 o más de 5)"], fontsize=8.5)
ax.set_yticks([1, 2, 3, 4]); ax.set_yticklabels(["1 Cosmético", "2 Menor", "3 Mayor", "4 Catastrófico"], fontsize=8.5)
ax.set_xlabel("Frecuencia", fontsize=9); ax.set_ylabel("Severidad (Nielsen, 0 a 4)", fontsize=9)
for sp in ax.spines.values(): sp.set_visible(False)
ax.tick_params(length=0)
ax.set_title("Matriz de priorización: severidad × frecuencia (número en la esquina = puntaje)", fontsize=9.5)
fig.tight_layout(); fig.savefig("matriz-priorizacion.png", dpi=200)
