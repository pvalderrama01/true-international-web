// Genera tools/map.json: mapa del mundo en puntos, ubicación de oficinas y arcos hacia Miami.
// Uso: cd tools && npm install && node make-map.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import { feature } from 'topojson-client';
import { geoEqualEarth, geoContains } from 'd3-geo';

const topo = JSON.parse(readFileSync(new URL('./node_modules/world-atlas/land-110m.json', import.meta.url)));
const land = feature(topo, topo.objects.land);

// Proyección Equal Earth centrada en 10° E: las Américas a la izquierda, Asia a la derecha.
const W = 1000;
const projection = geoEqualEarth().rotate([-10, 0]).fitWidth(W, { type: 'Sphere' });

// Recorte vertical: de 72° N a 56° S (sin Antártida).
const yTop = projection([10, 72])[1];
const yBottom = projection([10, -56])[1];
const H = Math.round(yBottom - yTop);
const shift = (p) => [p[0], p[1] - yTop];

// Puntos de tierra en una grilla regular.
const STEP = 7.2;
const parts = [];
for (let y = STEP / 2; y < H; y += STEP) {
  for (let x = STEP / 2; x < W; x += STEP) {
    const ll = projection.invert([x, y + yTop]);
    if (!ll || Number.isNaN(ll[0])) continue;
    if (geoContains(land, ll)) parts.push(`M${x.toFixed(1)} ${y.toFixed(1)}h0`);
  }
}

const places = [
  { id: 'miami', lon: -80.19, lat: 25.76, kind: 'hq' },
  { id: 'madrid', lon: -3.7, lat: 40.42, kind: 'office' },
  { id: 'riga', lon: 24.11, lat: 56.95, kind: 'office' },
  { id: 'santiago', lon: -70.67, lat: -33.45, kind: 'office' },
  { id: 'buenosaires', lon: -58.38, lat: -34.6, kind: 'office' },
  { id: 'shanghai', lon: 121.47, lat: 31.23, kind: 'agent' },
  { id: 'bangkok', lon: 100.5, lat: 13.75, kind: 'agent' },
];

const nodes = places.map((p) => {
  const [x, y] = shift(projection([p.lon, p.lat]));
  return { ...p, x: +x.toFixed(1), y: +y.toFixed(1), px: +((x / W) * 100).toFixed(2), py: +((y / H) * 100).toFixed(2) };
});

// Arcos desde Miami: curva cuadrática con el punto de control desplazado de forma perpendicular.
const hub = nodes.find((n) => n.kind === 'hq');
// Positivo: el arco se curva hacia el norte en rutas al este y hacia el este en rutas al sur.
const bend = { madrid: 0.2, riga: 0.32, shanghai: -0.1, bangkok: -0.2, santiago: -0.25, buenosaires: 0.25 };
const arcs = nodes
  .filter((n) => n.kind !== 'hq')
  .map((n) => {
    const dx = n.x - hub.x;
    const dy = n.y - hub.y;
    const k = bend[n.id] ?? 0.2;
    const cx = (hub.x + n.x) / 2 + dy * k;
    const cy = (hub.y + n.y) / 2 - dx * k;
    return { id: n.id, d: `M${hub.x} ${hub.y}Q${cx.toFixed(1)} ${cy.toFixed(1)} ${n.x} ${n.y}` };
  });

writeFileSync(
  new URL('./map.json', import.meta.url),
  JSON.stringify({ W, H, step: STEP, dots: parts.join(''), nodes, arcs }, null, 1)
);
console.log(`map.json: ${W}x${H}, ${parts.length} puntos, ${nodes.length} nodos`);
