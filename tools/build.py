"""Genera el sitio estático en public/.

Uso (desde la raíz del repositorio):
    pip install jinja2
    python3 tools/build.py

Los textos están en tools/content.py, las ilustraciones en tools/graphics.py,
el estilo en public/assets/site.css y el comportamiento en public/assets/site.js.
"""

import json
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup

import content
import graphics

# Dirección pública del sitio. Cuando el dominio propio esté conectado en Netlify,
# cambiar por "https://trueinternational.us" y volver a generar.
BASE = "https://true-international.netlify.app"
UPDATED = "2026-12-01"

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
PUBLIC = ROOT / "public"
ASSETS = PUBLIC / "assets"

env = Environment(loader=FileSystemLoader(TOOLS), autoescape=True, trim_blocks=True, lstrip_blocks=True)
MAP = json.loads((TOOLS / "map.json").read_text(encoding="utf-8"))
ICONS = {name: Markup(graphics.icon(name)) for name in graphics.ICONS}
C = content.CONTACT


def jsonld(t):
    places = [
        ("Miami", "US"),
        ("Madrid", "ES"),
        ("Riga", "LV"),
        ("Santiago", "CL"),
        ("Buenos Aires", "AR"),
    ]
    data = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "True International",
        "legalName": "True International LLC",
        "url": f"{BASE}/",
        "description": t["meta_description"],
        "slogan": t["hero_h1"],
        "email": C["email"],
        "telephone": "+1-786-531-0202",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "6705 NW 36th Street, Suite 440",
            "addressLocality": "Miami",
            "addressRegion": "FL",
            "postalCode": "33166",
            "addressCountry": "US",
        },
        "location": [
            {
                "@type": "Place",
                "name": f"True International {city}",
                "address": {"@type": "PostalAddress", "addressLocality": city, "addressCountry": cc},
            }
            for city, cc in places
        ],
        "contactPoint": {
            "@type": "ContactPoint",
            "contactType": "sales",
            "email": C["email"],
            "telephone": "+1-786-531-0202",
            "availableLanguage": ["es", "en"],
        },
        "knowsAbout": [
            "International freight",
            "Procurement at origin",
            "Air freight",
            "Ocean freight",
            "Dangerous goods logistics",
            "Project cargo",
        ],
    }
    text = json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")
    return Markup(text)


def render_home(t, out):
    page = env.get_template("template.html").render(
        t=t,
        c=C,
        base=BASE,
        mark=Markup(graphics.MARK),
        lineup=Markup(graphics.lineup_svg(t)),
        lineup_x=graphics.LINEUP_X,
        map=Markup(graphics.map_svg(MAP, t)),
        nodes=MAP["nodes"],
        office_order=content.OFFICE_ORDER,
        agent_order=content.AGENT_ORDER,
        icons=ICONS,
        jsonld=jsonld(t),
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")


def render_simple(out, lang, root, home, title, blocks):
    page = env.get_template("simple.html").render(
        lang=lang, root=root, home=home, title=title, blocks=blocks, mark=Markup(graphics.MARK)
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")


def main():
    ES, EN = content.ES, content.EN
    ASSETS.mkdir(parents=True, exist_ok=True)

    render_home(ES, PUBLIC / "index.html")
    render_home(EN, PUBLIC / "en" / "index.html")

    render_simple(
        PUBLIC / "gracias" / "index.html", "es", "../", "../", ES["thanks_title"],
        [{"lang": "es", "h1": ES["thanks_h1"], "p": ES["thanks_p"], "link": ES["thanks_back"], "href": "../"}],
    )
    render_simple(
        PUBLIC / "en" / "thanks" / "index.html", "en", "../../", "../", EN["thanks_title"],
        [{"lang": "en", "h1": EN["thanks_h1"], "p": EN["thanks_p"], "link": EN["thanks_back"], "href": "../"}],
    )
    render_simple(
        PUBLIC / "404.html", "es", "/", "/", "Página no encontrada | True International",
        [
            {"lang": "es", "h1": "Esta página no existe.", "p": "Puede que el enlace esté mal escrito o que la página se haya movido.", "link": "Ir al inicio", "href": "/"},
            {"lang": "en", "h1": "This page doesn't exist.", "p": "The link may be mistyped, or the page may have moved.", "link": "Go to the home page", "href": "/en/"},
        ],
    )

    (ASSETS / "favicon.svg").write_text(graphics.FAVICON, encoding="utf-8")

    fonts = ASSETS / "fonts"
    fonts.mkdir(exist_ok=True)
    src = TOOLS / "node_modules" / "@fontsource-variable"
    for pkg, name in (
        ("inter", "inter-latin-wght-normal.woff2"),
        ("space-grotesk", "space-grotesk-latin-wght-normal.woff2"),
    ):
        f = src / pkg / "files" / name
        if f.exists():
            shutil.copyfile(f, fonts / name)
        elif not (fonts / name).exists():
            raise SystemExit(f"Falta la fuente {name}: ejecuta 'npm install' en tools/")

    (PUBLIC / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nDisallow: /gracias/\nDisallow: /en/thanks/\n\n"
        f"Sitemap: {BASE}/sitemap.xml\n",
        encoding="utf-8",
    )

    alt = (
        f'<xhtml:link rel="alternate" hreflang="es" href="{BASE}/"/>'
        f'<xhtml:link rel="alternate" hreflang="en" href="{BASE}/en/"/>'
    )
    (PUBLIC / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        f"<url><loc>{BASE}/</loc>{alt}<lastmod>{UPDATED}</lastmod></url>\n"
        f"<url><loc>{BASE}/en/</loc>{alt}<lastmod>{UPDATED}</lastmod></url>\n"
        "</urlset>\n",
        encoding="utf-8",
    )

    offices = ", ".join(EN["places"][i]["city"] for i in content.OFFICE_ORDER)
    agents = ", ".join(EN["places"][i]["city"] for i in content.AGENT_ORDER)
    buy = "; ".join(f'{b["t"]} ({b["o"]})' for b in EN["buy"])
    (PUBLIC / "llms.txt").write_text(
        "# True International\n\n"
        "> International logistics and procurement company headquartered in Miami. We buy at origin for our "
        "clients, ship by air, sea and land, clear customs, warehouse and deliver door to door. Commercial and "
        "industrial cargo only: pallets, containers and project cargo, no parcels.\n\n"
        "## Services\n\n"
        f"- Procurement at origin: {buy}.\n"
        "- Air freight, including charters with Antonov aircraft for oversized cargo.\n"
        "- Ocean freight as an NVOCC (full and consolidated containers) and project cargo.\n"
        "- Land freight (full and less-than-truckload) and rail coordination.\n"
        "- Customs clearance, in-transit warehousing and cargo insurance.\n"
        "- Special cargo: dangerous goods (IATA, IMDG, 49 CFR, in alliance with DGM), ITAR-regulated cargo "
        "and project cargo.\n\n"
        "## Locations\n\n"
        f"- Offices: {offices}. Miami is the headquarters.\n"
        f"- Agents: {agents}.\n\n"
        "## Contact\n\n"
        f"- Email: {C['email']}\n"
        f"- Phone: {C['phone']}\n"
        f"- Website in Spanish: {BASE}/\n"
        f"- Website in English: {BASE}/en/\n",
        encoding="utf-8",
    )
    print("Sitio generado en", PUBLIC)


if __name__ == "__main__":
    main()
