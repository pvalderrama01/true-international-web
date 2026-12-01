"""Textos del sitio en español e inglés.

Para cambiar un texto, edítalo aquí y vuelve a generar el sitio con:
    python3 tools/build.py
"""

CONTACT = {
    "email": "pvalderrama@trueinternational.us",
    "phone": "+1 (786) 531-0202",
    "phone_href": "+17865310202",
}

ES = {
    "lang": "es",
    "locale": "es_CL",
    "path": "/",
    "root": "",
    "alt_href": "en/",
    "alt_lang": "en",
    "alt_label": "English",
    "home_href": "./",
    "og_image": "og-es.png",
    "meta_title": "True International | Compra, logística y aduana puerta a puerta",
    "meta_description": (
        "Compramos en origen, transportamos por aire, mar y tierra, desaduanamos y entregamos en su puerta. "
        "Oficinas en Miami, Madrid, Riga, Santiago y Buenos Aires."
    ),
    "skip": "Saltar al contenido",
    "menu": "Menú",
    "nav_label": "Secciones",
    "nav": [
        ("#servicios", "Servicios"),
        ("#como", "Cómo trabajamos"),
        ("#compras", "Compras"),
        ("#red", "Red global"),
    ],
    "cta_quote": "Pedir cotización",
    "cta_how": "Cómo trabajamos",
    "hero_h1": "De un chip a un tren.",
    "hero_lead": (
        "Compramos en origen, transportamos, desaduanamos y entregamos en su puerta. "
        "Una sola empresa para toda su cadena de suministro."
    ),
    "hero_note": "Carga comercial e industrial: pallets, contenedores y proyectos. No hacemos paquetería.",
    "lineup_alt": (
        "Ilustración: un chip, una caja, un pallet, un contenedor, un neumático minero y una locomotora, "
        "de menor a mayor."
    ),
    "lineup_labels": ["Chip", "Caja", "Pallet", "Contenedor de 20 pies", "Neumático minero", "Locomotora"],
    "container_mark": "MAX. GROSS 30.480 KG",
    "sol_h2": "Importar en volumen suele exigir cinco empresas. Nosotros somos las cinco.",
    "sol_parts": ["Proveedor", "Flete", "Aduana", "Bodega", "Entrega"],
    "sol_before_label": "Lo habitual",
    "sol_before_note": "Cinco contratos, cinco facturas y nadie responsable del total.",
    "sol_after_label": "Con True International",
    "sol_after_note": "Un contrato, una factura y un responsable, de la fábrica a su puerta.",
    "how_h2": "Usted nos dice qué necesita y a qué precio. Nosotros hacemos el resto.",
    "steps": [
        {"t": "Pedido", "d": "Producto, volumen, precio objetivo y plazo."},
        {"t": "Búsqueda", "d": "Cotizamos con proveedores que conocemos en origen.", "key": True},
        {"t": "Compra", "d": "Compramos por usted en origen.", "key": True},
        {"t": "Transporte", "d": "Aire, mar o tierra, con la carga asegurada."},
        {"t": "Aduana", "d": "Desaduanaje y bodega en tránsito."},
        {"t": "Entrega", "d": "En su puerta o en su bodega."},
    ],
    "steps_note": (
        "En ámbar, lo que nos diferencia de un agente de carga: compramos por usted. "
        "Y le informamos cada hito, de la compra a la entrega."
    ),
    "svc_h2": "Aire, mar y tierra, puerta a puerta.",
    "services": [
        {
            "icon": "plane",
            "t": "Aéreo",
            "d": "Carga general y urgente, espacio en vuelos regulares y vuelos chárter, incluidos aviones Antonov para carga sobredimensionada.",
        },
        {"icon": "ship", "t": "Marítimo", "d": "Contenedores completos y consolidados como NVOCC, y carga de proyecto."},
        {"icon": "truck", "t": "Terrestre", "d": "Camión completo y consolidado, y coordinación ferroviaria."},
        {
            "icon": "customs",
            "t": "Aduana, bodega y seguro",
            "d": "Desaduanaje, almacenaje en tránsito y seguro de carga de origen a destino.",
        },
    ],
    "spc_h2": "Carga especial: lo que otros no pueden mover.",
    "special": [
        {
            "icon": "hazmat",
            "t": "Mercancías peligrosas",
            "d": "Especialistas certificados en IATA, IMDG y 49 CFR, en alianza con DGM y su red de bodegas H-Class en Houston, Dallas, Atlanta, Miami y Nueva Jersey.",
        },
        {
            "icon": "shield",
            "t": "Defensa y carga regulada",
            "d": "Empresa registrada ITAR, con experiencia en logística de defensa en Estados Unidos y Europa. Cada embarque viaja con la licencia o autorización que corresponda.",
        },
        {
            "icon": "crane",
            "t": "Carga de proyecto",
            "d": "Maquinaria, equipos industriales y carga sobredimensionada, con embalaje y crating profesional.",
        },
    ],
    "buy_h2": "Compramos por usted, con proveedores directos en cada origen.",
    "buy_lead": (
        "Usted nos da el producto y el precio objetivo; nosotros negociamos en origen y le entregamos la carga lista. "
        "Si lo que busca no está en la lista, pregúntenos."
    ),
    "buy": [
        {"o": "EE. UU. y China", "t": "Repuestos y maquinaria", "d": "Para minería, construcción e industria."},
        {"o": "Global", "t": "Construcción", "d": "Materiales y equipos para obra."},
        {"o": "Letonia", "t": "Madera y tableros", "d": "Madera aserrada y tableros prensados del Báltico."},
        {"o": "China", "t": "Electrónica", "d": "De componentes a equipos terminados."},
        {"o": "Sudeste asiático", "t": "Textil y confección", "d": "Fábricas que visitamos en terreno."},
        {"o": "Latinoamérica", "t": "Fruta y alimentos", "d": "Productos frescos y procesados."},
    ],
    "net_h2": "Presencia donde se compra y donde se vende.",
    "map_alt": (
        "Mapa con las oficinas de True International en Miami, Madrid, Riga, Santiago y Buenos Aires, "
        "y agentes en Shanghái y Bangkok, conectados con la sede de Miami."
    ),
    "net_offices": "Oficinas",
    "net_agents": "Agentes",
    "hq": "Sede principal",
    "places": {
        "miami": {"city": "Miami", "role": "Operación, aduana y bodega para las Américas."},
        "madrid": {"city": "Madrid", "role": "Puerta de entrada a Europa y conexión con Latinoamérica."},
        "riga": {"city": "Riga", "role": "Hub báltico de consolidación, almacenaje y carga de proyecto."},
        "santiago": {"city": "Santiago", "role": "Clientes, operación local y entrega final en Chile."},
        "buenosaires": {"city": "Buenos Aires", "role": "Clientes, operación local y entrega final en Argentina."},
        "shanghai": {"city": "Shanghái", "role": "Compras y salida de carga desde China."},
        "bangkok": {"city": "Bangkok", "role": "Compras y coordinación en el sudeste asiático."},
    },
    "net_more": "Además, socios y agentes en todo el mundo.",
    "lead_h2": "Más de 30 años en logística internacional.",
    "lead_name": "Paulo Valderrama",
    "lead_role": "CEO y director",
    "lead_p": [
        "Fue vicepresidente de logística de Panalpina, hoy parte de DSV, y ha trabajado en distintas empresas de logística. Ha liderado proyectos portuarios y ferroviarios y operaciones de carga chárter con aviones Antonov.",
        "En True International, cada operación tiene a alguien que responde personalmente por ella.",
    ],
    "q_h2": "Cuéntenos qué necesita. Nosotros lo traemos.",
    "q_lead": "Le respondemos con una propuesta que incluye compra, transporte, aduana y entrega.",
    "form": {
        "name": "Nombre",
        "company": "Empresa",
        "email": "Correo",
        "phone": "Teléfono (opcional)",
        "need": "¿Qué necesita?",
        "need_ph": "Producto o carga, cantidad aproximada y especificaciones",
        "origin": "Origen (si lo sabe)",
        "origin_ph": "Ej.: Shanghái, China",
        "destination": "Destino",
        "destination_ph": "Ej.: Antofagasta, Chile",
        "volume": "Volumen aproximado",
        "volume_opts": [
            "Algunos pallets",
            "Un contenedor completo",
            "Varios contenedores",
            "Carga de proyecto o sobredimensionada",
            "Aún no lo sé",
        ],
        "deadline": "Plazo deseado",
        "deadline_ph": "Ej.: antes de marzo",
        "submit": "Enviar solicitud",
        "privacy": "Usamos sus datos solo para responder esta solicitud.",
        "honeypot": "No completar este campo",
        "subject": "Nueva solicitud de cotización desde la web",
        "sending": "Enviando…",
        "ok": "Recibimos su solicitud. Le escribiremos al correo que nos dejó.",
        "fallback": "No pudimos enviar el formulario desde esta página. Envíe su solicitud por correo y la respondemos igual:",
        "mail_btn": "Escribir correo",
        "copy_btn": "Copiar datos",
        "copied": "Datos copiados",
        "mail_subject": "Solicitud de cotización",
    },
    "direct": "También puede escribirnos directamente",
    "location": "6705 NW 36th Street, Suite 440, Miami, FL 33166, EE. UU.",
    "footer_offices": "Oficinas",
    "footer_contact": "Contacto",
    "rights": "© 2026 True International LLC",
    "thanks_title": "Gracias | True International",
    "thanks_h1": "Recibimos su solicitud.",
    "thanks_p": "Le escribiremos al correo que nos dejó.",
    "thanks_back": "Volver al inicio",
    "thanks_path": "/gracias/",
}

EN = {
    "lang": "en",
    "locale": "en_US",
    "path": "/en/",
    "root": "../",
    "alt_href": "../",
    "alt_lang": "es",
    "alt_label": "Español",
    "home_href": "./",
    "og_image": "og-en.png",
    "meta_title": "True International | Sourcing, freight and customs, door to door",
    "meta_description": (
        "We buy at origin, ship by air, sea and land, clear customs and deliver to your door. "
        "Offices in Miami, Madrid, Riga, Santiago and Buenos Aires."
    ),
    "skip": "Skip to content",
    "menu": "Menu",
    "nav_label": "Sections",
    "nav": [
        ("#servicios", "Services"),
        ("#como", "How we work"),
        ("#compras", "Sourcing"),
        ("#red", "Global network"),
    ],
    "cta_quote": "Request a quote",
    "cta_how": "How we work",
    "hero_h1": "From a chip to a train.",
    "hero_lead": (
        "We buy at origin, ship, clear customs and deliver to your door. "
        "One company for your entire supply chain."
    ),
    "hero_note": "Commercial and industrial cargo: pallets, containers and projects. No parcels.",
    "lineup_alt": (
        "Illustration: a chip, a box, a pallet, a container, a mining tire and a locomotive, from smallest to largest."
    ),
    "lineup_labels": ["Chip", "Box", "Pallet", "20-foot container", "Mining tire", "Locomotive"],
    "container_mark": "MAX. GROSS 30,480 KG",
    "sol_h2": "Importing at volume usually takes five companies. We are all five.",
    "sol_parts": ["Supplier", "Freight", "Customs", "Warehouse", "Delivery"],
    "sol_before_label": "The usual way",
    "sol_before_note": "Five contracts, five invoices and no one accountable for the whole.",
    "sol_after_label": "With True International",
    "sol_after_note": "One contract, one invoice and one accountable partner, from the factory to your door.",
    "how_h2": "Tell us what you need and your target price. We handle the rest.",
    "steps": [
        {"t": "Order", "d": "Product, volume, target price and deadline."},
        {"t": "Sourcing", "d": "We get quotes from suppliers we know at origin.", "key": True},
        {"t": "Purchase", "d": "We buy for you at origin.", "key": True},
        {"t": "Freight", "d": "Air, sea or land, with the cargo insured."},
        {"t": "Customs", "d": "Clearance and in-transit warehousing."},
        {"t": "Delivery", "d": "To your door or your warehouse."},
    ],
    "steps_note": (
        "In amber, what sets us apart from a freight forwarder: we buy for you. "
        "And we report every milestone, from purchase to delivery."
    ),
    "svc_h2": "Air, sea and land, door to door.",
    "services": [
        {
            "icon": "plane",
            "t": "Air",
            "d": "General and urgent cargo, space on scheduled flights and charters, including Antonov aircraft for oversized cargo.",
        },
        {"icon": "ship", "t": "Ocean", "d": "Full and consolidated container loads as an NVOCC, plus project cargo."},
        {"icon": "truck", "t": "Land", "d": "Full and less-than-truckload trucking, and rail coordination."},
        {
            "icon": "customs",
            "t": "Customs, warehousing and insurance",
            "d": "Customs clearance, in-transit storage and cargo insurance from origin to destination.",
        },
    ],
    "spc_h2": "Special cargo: what others can't move.",
    "special": [
        {
            "icon": "hazmat",
            "t": "Dangerous goods",
            "d": "Specialists certified in IATA, IMDG and 49 CFR, in alliance with DGM and its network of H-Class warehouses in Houston, Dallas, Atlanta, Miami and New Jersey.",
        },
        {
            "icon": "shield",
            "t": "Defense and regulated cargo",
            "d": "ITAR-registered company with defense logistics experience in the United States and Europe. Every shipment travels under the license or authorization it requires.",
        },
        {
            "icon": "crane",
            "t": "Project cargo",
            "d": "Machinery, industrial equipment and oversized cargo, with professional packing and crating.",
        },
    ],
    "buy_h2": "We buy for you, with direct suppliers at every origin.",
    "buy_lead": (
        "You give us the product and the target price; we negotiate at origin and deliver the cargo ready. "
        "If what you need isn't on the list, ask us."
    ),
    "buy": [
        {"o": "USA and China", "t": "Spare parts and machinery", "d": "For mining, construction and industry."},
        {"o": "Global", "t": "Construction", "d": "Building materials and site equipment."},
        {"o": "Latvia", "t": "Timber and boards", "d": "Sawn timber and pressed boards from the Baltics."},
        {"o": "China", "t": "Electronics", "d": "From components to finished equipment."},
        {"o": "Southeast Asia", "t": "Textiles and apparel", "d": "Factories we visit in person."},
        {"o": "Latin America", "t": "Fruit and food", "d": "Fresh and processed products."},
    ],
    "net_h2": "Present where goods are bought and where they are sold.",
    "map_alt": (
        "Map of True International offices in Miami, Madrid, Riga, Santiago and Buenos Aires, "
        "and agents in Shanghai and Bangkok, linked to the Miami headquarters."
    ),
    "net_offices": "Offices",
    "net_agents": "Agents",
    "hq": "Headquarters",
    "places": {
        "miami": {"city": "Miami", "role": "Operations, customs and warehousing for the Americas."},
        "madrid": {"city": "Madrid", "role": "Gateway to Europe and link to Latin America."},
        "riga": {"city": "Riga", "role": "Baltic hub for consolidation, storage and project cargo."},
        "santiago": {"city": "Santiago", "role": "Clients, local operations and final delivery in Chile."},
        "buenosaires": {"city": "Buenos Aires", "role": "Clients, local operations and final delivery in Argentina."},
        "shanghai": {"city": "Shanghai", "role": "Sourcing and export cargo from China."},
        "bangkok": {"city": "Bangkok", "role": "Sourcing and regional coordination in Southeast Asia."},
    },
    "net_more": "Plus partners and agents worldwide.",
    "lead_h2": "More than 30 years in international logistics.",
    "lead_name": "Paulo Valderrama",
    "lead_role": "CEO and Director",
    "lead_p": [
        "He was VP of Logistics at Panalpina, now part of DSV, and has worked across several logistics companies. He has led port and rail projects and charter operations with Antonov aircraft.",
        "At True International, every shipment has someone who answers for it personally.",
    ],
    "q_h2": "Tell us what you need. We'll bring it to you.",
    "q_lead": "We reply with a proposal that covers purchase, freight, customs and delivery.",
    "form": {
        "name": "Name",
        "company": "Company",
        "email": "Email",
        "phone": "Phone (optional)",
        "need": "What do you need?",
        "need_ph": "Product or cargo, approximate quantity and specifications",
        "origin": "Origin (if known)",
        "origin_ph": "e.g. Shanghai, China",
        "destination": "Destination",
        "destination_ph": "e.g. Antofagasta, Chile",
        "volume": "Approximate volume",
        "volume_opts": [
            "A few pallets",
            "One full container",
            "Several containers",
            "Project or oversized cargo",
            "Not sure yet",
        ],
        "deadline": "Target date",
        "deadline_ph": "e.g. before March",
        "submit": "Send request",
        "privacy": "We only use your details to answer this request.",
        "honeypot": "Leave this field empty",
        "subject": "New quote request from the website",
        "sending": "Sending…",
        "ok": "We received your request. We'll write to the email you gave us.",
        "fallback": "We couldn't send the form from this page. Email your request and we'll answer it just the same:",
        "mail_btn": "Write an email",
        "copy_btn": "Copy details",
        "copied": "Details copied",
        "mail_subject": "Quote request",
    },
    "direct": "Or write to us directly",
    "location": "6705 NW 36th Street, Suite 440, Miami, FL 33166, USA",
    "footer_offices": "Offices",
    "footer_contact": "Contact",
    "rights": "© 2026 True International LLC",
    "thanks_title": "Thank you | True International",
    "thanks_h1": "We received your request.",
    "thanks_p": "We'll write to the email you gave us.",
    "thanks_back": "Back to the home page",
    "thanks_path": "/en/thanks/",
}

OFFICE_ORDER = ["miami", "madrid", "riga", "santiago", "buenosaires"]
AGENT_ORDER = ["shanghai", "bangkok"]
