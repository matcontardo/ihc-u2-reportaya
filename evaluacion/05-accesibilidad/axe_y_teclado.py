"""Verificacion de accesibilidad del prototipo ReportaYa (IHC U3).
Ejecuta axe-core en las 13 pantallas de v2 (media-fidelidad) y v3 (v3-iteracion)
y recorre con teclado el camino sin QR de la v3.
Requisitos: pip install playwright && playwright install chromium ; npm install axe-core
Uso: python axe_y_teclado.py ruta/a/node_modules/axe-core/axe.min.js
"""
import json, sys, pathlib
from playwright.sync_api import sync_playwright
RAIZ = pathlib.Path(__file__).resolve().parents[2] / "prototipo"
AXE = open(sys.argv[1]).read()
PANTALLAS = ["inicio", "escanear", "lista", "confirmar", "problema", "gravedad", "revisar",
             "enviado", "misreportes", "detalle", "responder", "cerrado", "reabierto"]
REGLAS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice']
res = {}
with sync_playwright() as p:
    nav = p.chromium.launch(); pg = nav.new_page(viewport={"width": 420, "height": 820})
    for version in ["media-fidelidad", "v3-iteracion"]:
        res[version] = {}
        for s in PANTALLAS:
            pg.goto((RAIZ / version / "index.html").as_uri() + "?" + s + "&demo")
            pg.add_script_tag(content=AXE)
            res[version][s] = pg.evaluate("async (r) => (await axe.run(document, {runOnly: {type: 'tag', values: r}})).violations.map(v => ({id: v.id, impacto: v.impact, nodos: v.nodes.length}))", REGLAS)
    # recorrido con teclado (v3): inicio -> lista -> Cinta de entrada -> Si, es esta -> opcion
    pg.goto((RAIZ / "v3-iteracion" / "index.html").as_uri())
    foco = lambda: pg.evaluate("() => document.activeElement.tagName + ' | ' + (document.activeElement.innerText || '').slice(0, 40).replace(/\\n/g, ' ')")
    log = []
    for tecla in ["Tab", "Enter", "Tab", "Tab", "Enter", "Tab", "Enter", "Tab", "Enter", "Tab", "Tab", "Enter"]:
        pg.keyboard.press(tecla); log.append(f"{tecla} -> {foco()}")
    res["teclado_v3"] = log
    nav.close()
json.dump(res, open(pathlib.Path(__file__).with_name("resultados-axe.json"), "w"), ensure_ascii=False, indent=1)
for v in ["media-fidelidad", "v3-iteracion"]:
    print(v, "incidencias:", sum(x["nodos"] for s in res[v].values() for x in s))
print("\n".join(log))
