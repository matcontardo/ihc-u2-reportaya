"""Calculo de metricas de usabilidad y UX - ReportaYa (IHC Unidad 3).
Lee los CSV de 03-prueba-usabilidad/ y escribe resultados.md y los graficos .png.
Uso: python calculo_metricas.py   (desde la carpeta evaluacion/04-metricas)
NOTA: los datos de participantes son simulados (acordado en clase para esta evaluacion).
"""
import csv, math, statistics as st, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.join(AQUI, "..", "03-prueba-usabilidad")
TAREAS = {"T1": "T1 · Reportar con QR", "T2": "T2 · Reportar sin QR (lista)", "T3": "T3 · Seguir y confirmar"}
METAS = {"exito": 0.80, "tiempo_T1": 60, "seq": 5.5, "sus": 68}

def leer(nombre):
    with open(os.path.join(DATOS, nombre), encoding="utf-8") as f:
        return list(csv.DictReader(f))

def wald_ajustado(x, n, z=1.96):
    """Intervalo de confianza de Wald ajustado (Sauro & Lewis, 2016) para tasas con n pequeno."""
    n_adj = n + z * z
    p = (x + z * z / 2) / n_adj
    m = z * math.sqrt(p * (1 - p) / n_adj)
    return max(0, p - m), min(1, p + m)

def sus(fila):
    r = [int(fila[f"i{i}"]) for i in range(1, 11)]
    contrib = [(v - 1) if i % 2 == 0 else (5 - v) for i, v in enumerate(r)]  # i=0 es el item 1 (impar)
    return sum(contrib) * 2.5

ses = leer("datos-sesiones.csv")
res = {}
for t in TAREAS:
    filas = [f for f in ses if f["tarea"] == t]
    n = len(filas); x = sum(int(f["exito"]) for f in filas)
    ok = [int(f["tiempo_s"]) for f in filas if f["exito"] == "1"]
    lo, hi = wald_ajustado(x, n)
    res[t] = dict(n=n, exitos=x, tasa=x / n, ic=(lo, hi),
                  t_media=st.mean(ok), t_mediana=st.median(ok), t_min=min(ok), t_max=max(ok),
                  err_media=st.mean(int(f["errores"]) for f in filas),
                  seq=[int(f["seq"]) for f in filas])
total_x = sum(r["exitos"] for r in res.values()); total_n = sum(r["n"] for r in res.values())
sus_rows = leer("sus-respuestas.csv")
sus_p = {f["participante"]: sus(f) for f in sus_rows}
sus_vals = list(sus_p.values())

L = ["# Resultados de métricas (generado por calculo_metricas.py)", "",
     "> Datos de participantes simulados, acordado en clase para esta evaluación (n = 5).", "",
     "## Desempeño por tarea", "",
     "| Tarea | Éxito | Tasa | IC 95% (Wald ajustado) | Tiempo medio (exitosos) | Mediana | Rango | Errores medios | SEQ medio |",
     "|---|---|---|---|---|---|---|---|---|"]
for t, r in res.items():
    L.append(f"| {TAREAS[t]} | {r['exitos']}/{r['n']} | {r['tasa']:.0%} | {r['ic'][0]:.0%} – {r['ic'][1]:.0%} | {r['t_media']:.1f} s | {r['t_mediana']:.0f} s | {r['t_min']}–{r['t_max']} s | {r['err_media']:.1f} | {st.mean(r['seq']):.1f} |")
L += ["", f"Tasa de éxito global: {total_x}/{total_n} = {total_x/total_n:.1%}", "",
      f"T1 bajo la meta de 60 s: {sum(1 for f in ses if f['tarea']=='T1' and int(f['tiempo_s'])<=60)}/5", "",
      "## SUS por participante", "", "| Participante | SUS |", "|---|---|"]
L += [f"| {p} | {v:.1f} |" for p, v in sus_p.items()]
L += ["", f"SUS medio: {st.mean(sus_vals):.1f} · mediana {st.median(sus_vals):.1f} · DE {st.stdev(sus_vals):.1f} · rango {min(sus_vals):.1f}–{max(sus_vals):.1f}"]
open(os.path.join(AQUI, "resultados.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("\n".join(L))

# ---------- Graficos (un solo tono de verde + gris; meta como linea punteada) ----------
VERDE, GRIS, TXT = "#1f6f43", "#9a9a9a", "#333333"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": "#bbbbbb",
                     "axes.spines.top": False, "axes.spines.right": False})

fig, axs = plt.subplots(1, 3, figsize=(9.2, 3.2))
etiquetas = ["T1", "T2", "T3"]
# 1) Tasa de exito con IC
ax = axs[0]
tasas = [res[t]["tasa"] * 100 for t in etiquetas]
err = [[(res[t]["tasa"] - res[t]["ic"][0]) * 100 for t in etiquetas], [(res[t]["ic"][1] - res[t]["tasa"]) * 100 for t in etiquetas]]
ax.bar(etiquetas, tasas, color=VERDE, width=0.55, zorder=2)
ax.errorbar(etiquetas, tasas, yerr=err, fmt="none", ecolor=TXT, capsize=4, lw=1, zorder=3)
ax.axhline(80, ls="--", color=GRIS, lw=1); ax.text(1.5, 82, "meta 80%", ha="center", va="bottom", fontsize=8, color=TXT)
for i, v in enumerate(tasas): ax.text(i, 3, f"{v:.0f}%", ha="center", color="white", fontweight="bold")
ax.set_ylim(0, 105); ax.set_title("Tasa de éxito (IC 95%)", fontsize=10); ax.set_ylabel("%")
# 2) Tiempo en tarea: puntos individuales
ax = axs[1]
for i, t in enumerate(etiquetas):
    for f in [f for f in ses if f["tarea"] == t]:
        exito = f["exito"] == "1"
        ax.scatter(i, int(f["tiempo_s"]), s=40, color=VERDE if exito else "white", edgecolors=VERDE, linewidths=1.5, zorder=3)
    ax.hlines(res[t]["t_media"], i - 0.25, i + 0.25, color=TXT, lw=2, zorder=2)
ax.axhline(60, ls="--", color=GRIS, lw=1); ax.text(-0.4, 62, "meta T1: 60 s", fontsize=8, color=TXT)
ax.set_xticks(range(3)); ax.set_xticklabels(etiquetas); ax.set_ylim(0, 160)
ax.set_title("Tiempo en tarea (s)", fontsize=10)
ax.scatter([], [], color=VERDE, s=30, label="exitoso"); ax.scatter([], [], color="white", edgecolors=VERDE, s=30, label="no exitoso")
ax.plot([], [], color=TXT, lw=2, label="media exitosos"); ax.legend(fontsize=7, frameon=False, loc="upper right")
# 3) SEQ medio
ax = axs[2]
seqm = [st.mean(res[t]["seq"]) for t in etiquetas]
ax.bar(etiquetas, seqm, color=VERDE, width=0.55, zorder=2)
ax.axhline(5.5, ls="--", color=GRIS, lw=1); ax.text(1.5, 5.6, "meta 5,5", ha="center", va="bottom", fontsize=8, color=TXT)
for i, v in enumerate(seqm): ax.text(i, 1.3, f"{v:.1f}".replace(".", ","), ha="center", color="white", fontweight="bold")
ax.set_ylim(1, 7.3); ax.set_title("SEQ medio (1 a 7)", fontsize=10)
fig.text(0.01, 0.01, "Datos simulados, n = 5 participantes", fontsize=8, color=TXT, style="italic")
fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(os.path.join(AQUI, "metricas-desempeno.png"), dpi=200); plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 2.8))
ps = list(sus_p.keys()); vs = list(sus_p.values())
ax.barh(ps[::-1], vs[::-1], color=VERDE, height=0.55, zorder=2)
ax.axvline(68, ls="--", color=GRIS, lw=1); ax.text(67.5, 4.45, "referencia 68", fontsize=8, color=TXT, ha="right")
ax.axvline(st.mean(vs), color=TXT, lw=1.5); ax.text(st.mean(vs) + 0.8, 4.45, f"media {st.mean(vs):.1f}".replace(".", ","), fontsize=8, color=TXT)
for i, v in enumerate(vs[::-1]): ax.text(v - 1, i, f"{v:.1f}".replace(".", ","), va="center", ha="right", color="white", fontweight="bold", fontsize=9)
ax.set_xlim(0, 100); ax.set_title("Puntaje SUS por participante (0 a 100)", fontsize=10)
fig.text(0.01, 0.01, "Datos simulados, n = 5 participantes", fontsize=8, color=TXT, style="italic")
fig.tight_layout(rect=(0, 0.05, 1, 1)); fig.savefig(os.path.join(AQUI, "sus-participantes.png"), dpi=200); plt.close(fig)
