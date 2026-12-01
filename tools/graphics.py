"""Ilustraciones del sitio dibujadas en SVG: la fila "de un chip a un tren", el mapa y los íconos."""

from html import escape


def _esc(s):
    return escape(s, quote=True)


# Posición horizontal (en % del ancho) del centro de cada objeto de la fila, para las etiquetas.
LINEUP_X = [5.2, 12.4, 22.8, 42.3, 62.3, 83.6]


def lineup_svg(t):
    """Fila de objetos de menor a mayor: chip, caja, pallet, contenedor, neumático minero, locomotora."""
    o = []
    a = o.append
    a(
        '<svg class="lineup-svg" viewBox="0 104 1200 196" preserveAspectRatio="xMidYMax meet" '
        f'role="img" aria-label="{_esc(t["lineup_alt"])}">'
    )
    a(
        "<defs>"
        '<pattern id="corr" width="12" height="10" patternUnits="userSpaceOnUse">'
        '<rect width="12" height="10" fill="#E3952F"/><rect width="5" height="10" fill="#F4AE4E"/>'
        '<rect x="5" width="1.6" height="10" fill="#FAC97C"/></pattern>'
        '<pattern id="ticks" width="60" height="8" patternUnits="userSpaceOnUse">'
        '<rect width="1.2" height="7" fill="#35507A"/><rect x="12" width="1" height="3.5" fill="#2C4468"/>'
        '<rect x="24" width="1" height="3.5" fill="#2C4468"/><rect x="36" width="1" height="3.5" fill="#2C4468"/>'
        '<rect x="48" width="1" height="3.5" fill="#2C4468"/></pattern>'
        "</defs>"
    )
    # Muelle con regla
    a('<rect x="-20" y="282" width="1260" height="18" fill="#1A2C46"/>')
    a('<rect x="-20" y="282" width="1260" height="1.5" fill="#2E4870"/>')
    a('<rect x="0" y="284" width="1240" height="8" fill="url(#ticks)"/>')

    # Sombras en el piso (luz desde arriba a la izquierda)
    shade = 'fill="#07101D" opacity=".75"'
    for cx, rx in [(72, 10), (165, 26), (292, 54), (566, 118), (770, 58), (1070, 210)]:
        a(f'<ellipse cx="{cx}" cy="282.6" rx="{rx}" ry="3.2" {shade}/>')

    # 1. Chip, con lupa
    a('<g class="it-chip">')
    a('<line x1="62" y1="226" x2="62" y2="272" stroke="#F2A541" stroke-width="1.5" stroke-dasharray="3 4"/>')
    a('<circle cx="62" cy="168" r="56" fill="#182A42" stroke="#F2A541" stroke-width="2.5"/>')
    for i in range(6):
        x = 39 + i * 8.6
        a(f'<rect x="{x:.1f}" y="133" width="4" height="9" rx="1" fill="#B9C4D2"/>')
        a(f'<rect x="{x:.1f}" y="194" width="4" height="9" rx="1" fill="#8FA3BD"/>')
        y = 145 + i * 8.6
        a(f'<rect x="27" y="{y:.1f}" width="9" height="4" rx="1" fill="#B9C4D2"/>')
        a(f'<rect x="88" y="{y:.1f}" width="9" height="4" rx="1" fill="#8FA3BD"/>')
    a('<rect x="36" y="142" width="52" height="52" rx="5" fill="#2B3B52"/>')
    a('<path d="M37 192V147q0-4 4-4h45" fill="none" stroke="#4A6283" stroke-width="2"/>')
    a('<rect x="48" y="154" width="28" height="28" rx="3" fill="#1C2A3E"/>')
    a('<circle cx="54" cy="160" r="2.2" fill="#4A6283"/>')
    a('<rect x="56" y="275" width="12" height="7" rx="1.5" fill="#8FA3BD"/>')
    a('<rect x="56" y="275" width="12" height="1.6" rx=".8" fill="#D6DEE8"/>')
    a("</g>")

    # 2. Caja de cartón
    a('<g class="it-box">')
    a('<rect x="128" y="244" width="40" height="38" fill="#B88B57"/>')
    a('<polygon points="128,244 138,236 178,236 168,244" fill="#CFA673"/>')
    a('<polygon points="168,244 178,236 178,274 168,282" fill="#946C40"/>')
    a('<rect x="144" y="244" width="8" height="13" fill="#E0C08C"/>')
    a('<polygon points="144,244 152,244 162,236 154,236" fill="#EAD0A2"/>')
    a("</g>")

    # 3. Pallet con carga envuelta en film
    a('<g class="it-pallet">')
    a('<rect x="212" y="196" width="114" height="72" fill="#DCD5C7"/>')
    a('<polygon points="212,196 222,188 336,188 326,196" fill="#F0EBE2"/>')
    a('<polygon points="326,196 336,188 336,262 326,268" fill="#B7AE9C"/>')
    a('<path d="M250 196v72M288 196v72M212 232h114" stroke="#C2BAA9" stroke-width="1.3"/>')
    a('<path d="M220 262l24-58M258 262l22-52M298 258l18-44" stroke="#FFFFFF" stroke-width="3" opacity=".28"/>')
    a('<rect x="208" y="268" width="122" height="5" fill="#A57F4E"/>')
    a('<rect x="208" y="268" width="122" height="1.3" fill="#C99F66"/>')
    a('<polygon points="330,268 338,262 338,276 330,282" fill="#6E5231"/>')
    for x in (210, 263, 316):
        a(f'<rect x="{x}" y="273" width="12" height="7" fill="#7E5F38"/>')
    a('<rect x="208" y="280" width="122" height="2" fill="#7E5F38"/>')
    a("</g>")

    # 4. Contenedor de 20 pies (22G1)
    a('<g class="it-container">')
    a('<rect x="376" y="172" width="264" height="104" fill="url(#corr)"/>')
    a('<rect x="372" y="166" width="272" height="7" fill="#F9CA80"/>')
    a('<rect x="372" y="173" width="272" height="1.5" fill="#C47E25"/>')
    a('<rect x="372" y="275" width="272" height="7" fill="#B9731F"/>')
    a('<rect x="372" y="166" width="7" height="116" fill="#EDA342"/>')
    a('<rect x="637" y="166" width="7" height="116" fill="#BF7922"/>')
    for x, y in ((371, 165), (636, 165), (371, 275), (636, 275)):
        a(f'<rect x="{x}" y="{y}" width="9" height="8" rx="1" fill="#9E5D14"/>')
    a(
        '<text x="508" y="231" text-anchor="middle" font-family="Space Grotesk, Arial, sans-serif" '
        'font-size="21" font-weight="700" letter-spacing="2.4" fill="#0F1B2D">TRUE INTERNATIONAL</text>'
    )
    a(
        '<text x="628" y="191" text-anchor="end" font-family="Space Grotesk, Arial, sans-serif" '
        'font-size="11" font-weight="700" fill="#0F1B2D">22G1</text>'
    )
    a(
        '<text x="390" y="266" font-family="Space Grotesk, Arial, sans-serif" font-size="8.5" '
        f'font-weight="600" fill="#0F1B2D" opacity=".8">{_esc(t["container_mark"])}</text>'
    )
    a("</g>")

    # 5. Neumático minero
    a('<g class="it-tire" transform="translate(748 220)">')
    a('<circle r="62" fill="#22324A"/>')
    for i in range(26):
        a(f'<rect x="-5.5" y="-62" width="11" height="12" rx="2" fill="#2F4361" transform="rotate({i * 360 / 26:.2f})"/>')
    a('<circle r="47" fill="#1C2A3E"/>')
    a('<circle r="47" fill="none" stroke="#2A3B55" stroke-width="2"/>')
    a('<circle r="31" fill="#8FA3BD"/>')
    a('<path d="M-29 -10A31 31 0 0 1 -8 -30" fill="none" stroke="#D6DEE8" stroke-width="2.5" stroke-linecap="round"/>')
    a('<circle r="22" fill="#5D6F88"/>')
    for i in range(8):
        a(f'<circle cx="15.5" r="2" fill="#2B3B52" transform="rotate({i * 45})"/>')
    a('<circle r="8.5" fill="#B9C4D2"/>')
    a('<path d="M-56.4 -20.5A60 60 0 0 1 -10.4 -59.1" fill="none" stroke="#3E5677" stroke-width="3" stroke-linecap="round"/>')
    a("</g>")

    # 6. Locomotora (sale por el borde derecho)
    a('<g class="it-loco">')
    a('<rect x="816" y="278" width="440" height="3" fill="#8FA3BD"/>')
    for x in range(820, 1250, 18):
        a(f'<rect x="{x}" y="281" width="10" height="3" fill="#2E4870"/>')
    a('<rect x="830" y="240" width="12" height="8" fill="#2F4361"/>')
    a('<rect x="846" y="244" width="404" height="12" fill="#1C2A3E"/>')
    a('<rect x="1004" y="254" width="80" height="16" rx="6" fill="#2B3B52"/>')
    for bx in (872, 1092):
        a(f'<rect x="{bx}" y="254" width="124" height="16" rx="4" fill="#22324A"/>')
    for wx in (888, 934, 980, 1108, 1154, 1200):
        a(f'<circle cx="{wx}" cy="268" r="12" fill="#2F4361"/>')
        a(f'<circle cx="{wx}" cy="268" r="12" fill="none" stroke="#3E5677" stroke-width="1.5"/>')
        a(f'<circle cx="{wx}" cy="268" r="4.5" fill="#8FA3BD"/>')
    a('<rect x="938" y="152" width="320" height="92" fill="#E2DDD1"/>')
    for x in range(968, 1250, 34):
        a(f'<path d="M{x} 160v54" stroke="#CFC8BA" stroke-width="1.5"/>')
    a('<rect x="976" y="144" width="86" height="9" rx="2" fill="#C9C2B3"/>')
    a('<rect x="1124" y="146" width="40" height="7" rx="3" fill="#B9B2A3"/>')
    a('<rect x="1176" y="146" width="40" height="7" rx="3" fill="#B9B2A3"/>')
    a('<path d="M852 244V160q0-20 20-20h66v104z" fill="#ECE8DF"/>')
    a('<polygon points="852,200 842,212 842,244 852,244" fill="#C9C2B3"/>')
    a('<rect x="864" y="154" width="30" height="24" rx="3" fill="#182A42"/>')
    a('<rect x="900" y="154" width="28" height="24" rx="3" fill="#182A42"/>')
    a('<path d="M868 174l10-16M904 174l10-16" stroke="#3D5F8F" stroke-width="2"/>')
    a('<rect x="904" y="184" width="24" height="30" rx="2" fill="none" stroke="#C9C2B3" stroke-width="1.5"/>')
    a('<rect x="842" y="218" width="416" height="10" fill="#F2A541"/>')
    a('<rect x="842" y="231" width="416" height="3" fill="#F2A541" opacity=".75"/>')
    a('<rect x="842" y="236" width="416" height="8" fill="#C9C2B3"/>')
    a('<rect x="843" y="208" width="6" height="7" rx="1" fill="#F8E3B5"/>')
    a('<rect x="872" y="140" width="66" height="1.6" fill="#FFFFFF" opacity=".75"/>')
    a('<rect x="938" y="152" width="320" height="1.6" fill="#FFFFFF" opacity=".6"/>')
    a("</g>")
    a("</svg>")
    return "".join(o)


def map_svg(m, t):
    """Mapa del mundo en puntos con oficinas, agentes y arcos hacia Miami."""
    o = []
    a = o.append
    a(
        f'<svg class="map-svg" viewBox="0 0 {m["W"]} {m["H"]}" preserveAspectRatio="xMidYMid meet" '
        f'role="img" aria-label="{_esc(t["map_alt"])}">'
    )
    a(f'<path class="dots" d="{m["dots"]}" stroke-width="{m["step"] * 0.48:.2f}" stroke-linecap="round"/>')
    # Arcos: desde los orígenes de compra hacia Miami ("in") y desde Miami hacia Sudamérica ("out").
    outbound = {"santiago", "buenosaires"}
    a('<g class="arcs">')
    for arc in m["arcs"]:
        cls = "out" if arc["id"] in outbound else "in"
        a(f'<path class="arc {cls}" d="{arc["d"]}"/>')
    a("</g>")
    for n in m["nodes"]:
        if n["kind"] == "hq":
            a(f'<circle class="node-ring" cx="{n["x"]}" cy="{n["y"]}" r="13"/>')
            a(f'<circle class="node hq" cx="{n["x"]}" cy="{n["y"]}" r="7"/>')
        elif n["kind"] == "office":
            a(f'<circle class="node" cx="{n["x"]}" cy="{n["y"]}" r="5.5"/>')
        else:
            a(f'<circle class="node agent" cx="{n["x"]}" cy="{n["y"]}" r="5"/>')
    a("</svg>")
    return "".join(o)


ICONS = {
    "plane": '<path d="M21 12c0-.83-.67-1.5-1.5-1.5H14.6L9.8 4H7.6l2.4 6.5H5.4L3.9 8.4H2.4l.9 3.6-.9 3.6h1.5l1.5-2.1h4.6L7.6 20h2.2l4.8-6.5h4.9c.83 0 1.5-.67 1.5-1.5z"/>',
    "ship": '<path d="M2.5 15.5h19l-2.6 4H5.6z"/><path d="M5.5 15.5v-3h4v3M9.5 15.5v-6h4v6M13.5 15.5v-3h4v3"/><path d="M3 22c1.2 0 1.8-.6 3-.6s1.8.6 3 .6 1.8-.6 3-.6 1.8.6 3 .6 1.8-.6 3-.6 1.8.6 3 .6"/>',
    "truck": '<path d="M2.5 6.5h11V16h-11zM13.5 9.5h4l3 3.5v3h-7z"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "customs": '<path d="M3 20V9.5L12 4l9 5.5V20M2 20h20"/><path d="M8 20v-6.5h8V20M8 16h8M8 18h8"/>',
    "hazmat": '<path d="M12 2.5l9.5 9.5-9.5 9.5L2.5 12z"/><path d="M12 7.5v6M12 16.4v.1"/>',
    "shield": '<path d="M12 3l7.5 3v5.6c0 4.5-3.1 8.1-7.5 9.4-4.4-1.3-7.5-4.9-7.5-9.4V6z"/><path d="M8.8 12.3l2.2 2.2 4.3-4.5"/>',
    "crane": '<path d="M5 21V3.5h14.5M5 7.5l4-4M17 3.5v9M3 21h5"/><path d="M13.5 12.5h7V19h-7z"/>',
}


def icon(name):
    return (
        '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


MARK = (
    '<svg class="mark" viewBox="0 0 22 16" aria-hidden="true">'
    '<rect x="1" y="1.5" width="20" height="13" rx="1.6" fill="#F2A541"/>'
    '<path d="M5.5 4v8M9 4v8M12.5 4v8M16 4v8" stroke="#0F1B2D" stroke-width="1.4" opacity=".55"/></svg>'
)

FAVICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
    '<rect width="32" height="32" rx="7" fill="#0F1B2D"/>'
    '<rect x="5" y="9" width="22" height="14" rx="2" fill="#F2A541"/>'
    '<path d="M10 12v8M14 12v8M18 12v8M22 12v8" stroke="#0F1B2D" stroke-width="1.6" opacity=".55"/></svg>'
)
