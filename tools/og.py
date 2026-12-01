"""Genera las imágenes para compartir en redes (public/assets/og-es.png y og-en.png).

Uso (desde la raíz del repositorio, con el sitio ya generado):
    pip install playwright && python3 tools/og.py
Usa Chrome o Chromium instalado en el sistema.
"""

import asyncio
import functools
import shutil
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.async_api import async_playwright

import content
import graphics

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"

SUBLINE = {
    "es": "Compra en origen, transporte, aduana y entrega puerta a puerta.",
    "en": "Sourcing at origin, freight, customs and door-to-door delivery.",
}


def page(t):
    return f"""<!DOCTYPE html><html lang="{t['lang']}"><head><meta charset="utf-8">
<link rel="stylesheet" href="assets/site.css">
<style>
html,body{{margin:0;width:1200px;height:630px;overflow:hidden;background:#0F1B2D}}
.og{{width:1200px;height:630px;display:flex;flex-direction:column;color:#F6F4EF}}
.og-top{{padding:56px 72px 0;display:grid;gap:26px}}
.og .brand{{font-size:26px}} .og .mark{{width:36px;height:26px}}
.og h1{{font-size:104px;line-height:1;letter-spacing:-.035em}}
.og p{{font-size:28px;color:#D6DEE8}}
.og .lineup{{margin:auto 0 0;width:1200px}}
.og .lineup-labels{{display:none}}
</style></head><body><div class="og">
<div class="og-top"><span class="brand">{graphics.MARK}<span>True International</span></span>
<h1>{t['hero_h1']}</h1><p>{SUBLINE[t['lang']]}</p></div>
<figure class="lineup">{graphics.lineup_svg(t)}</figure></div></body></html>"""


async def shoot(port):
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=chrome, args=["--no-sandbox"])
        ctx = await browser.new_context(viewport={"width": 1200, "height": 630})
        pg = await ctx.new_page()
        for t in (content.ES, content.EN):
            tmp = PUBLIC / f"_og-{t['lang']}.html"
            tmp.write_text(page(t), encoding="utf-8")
            try:
                await pg.goto(f"http://127.0.0.1:{port}/{tmp.name}")
                await pg.evaluate("document.fonts.ready")
                await pg.wait_for_timeout(300)
                await pg.screenshot(path=str(PUBLIC / "assets" / t["og_image"]))
            finally:
                tmp.unlink(missing_ok=True)
        await browser.close()


def main():
    handler = functools.partial(SimpleHTTPRequestHandler, directory=str(PUBLIC))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        asyncio.run(shoot(server.server_address[1]))
    finally:
        server.shutdown()
    print("Imágenes para compartir generadas en", PUBLIC / "assets")


if __name__ == "__main__":
    main()
