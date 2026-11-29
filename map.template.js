const region = document.querySelector('#region');
const grade = document.querySelector('#grade');
const count = document.querySelector('#count');
const mapElement = document.querySelector('#map');
let map;
let layer;
const markers = new Map();

if (window.L) {
  mapElement.replaceChildren();
  map = L.map(mapElement, { scrollWheelZoom: false }).setView([25.2, 101.2], 6);
  const tileNotice = document.createElement('div');
  tileNotice.className = 'map-notice';
  tileNotice.setAttribute('role', 'status');
  mapElement.after(tileNotice);
  tileNotice.hidden = true;

  const basemap = L.tileLayer('https://basemaps.cartocdn.com/light_all/{z}/{x}/{y}.png', {
    maxZoom: 18,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> &copy; <a href="https://carto.com/attributions">CARTO</a>'
  });
  let loadedTiles = 0;
  let failedTiles = 0;
  basemap.on('loading', () => { loadedTiles = 0; failedTiles = 0; });
  basemap.on('tileload', () => { loadedTiles++; });
  basemap.on('tileerror', () => { failedTiles++; });
  basemap.on('load', () => {
    tileNotice.hidden = failedTiles === 0;
    tileNotice.textContent = loadedTiles
      ? '部分底图未能加载，候选点和交通枢纽仍可使用。'
      : '底图暂不可用，仍可点选候选位置，或在下方列表查看交通和详情。';
  });
  basemap.addTo(map);
  layer = L.layerGroup().addTo(map);
  const hubs = [
    ['昆明站', 25.018, 102.722], ['大理站', 25.584, 100.238], ['丽江站', 26.820, 100.248],
    ['香格里拉站', 27.848, 99.648], ['建水站', 23.686, 102.861], ['西双版纳站', 21.976, 100.756],
    ['保山站', 25.155, 99.171], ['罗平站', 24.91, 104.31], ['普者黑站', 24.017, 104.09]
  ];
  for (const [name, lat, lon] of hubs) {
    L.circleMarker([lat, lon], { radius: 4, color: '#4f5767', fillOpacity: 1 }).addTo(map).bindTooltip(name);
  }
} else {
  document.querySelectorAll('.locate').forEach(button => button.hidden = true);
}

function update() {
  const visible = points.filter(p => (!region.value || p.group === region.value) && (!grade.value || p.grade === grade.value));
  const ids = new Set(visible.map(p => p.id));
  count.value = visible.length + ' 个候选';
  for (const p of points) document.querySelector('#spot-' + p.id).hidden = !ids.has(p.id);
  if (!map) return;
  layer.clearLayers();
  markers.clear();
  for (const p of visible) {
    const color = { '专程': '#006a72', '顺路': '#5278bf', '看条件': '#aa5a24' }[p.grade];
    const marker = L.circleMarker([p.lat, p.lon], { radius: 8, color: '#fff', weight: 2, fillColor: color, fillOpacity: 1 }).addTo(layer);
    const link = document.createElement('a');
    link.href = 'spots/' + p.id + '.html';
    link.textContent = p.name + ' · 查看详情';
    marker.bindPopup(link).bindTooltip(p.name);
    markers.set(p.id, marker);
  }
  if (visible.length) map.fitBounds(visible.map(p => [p.lat, p.lon]), { padding: [25,25], maxZoom: 10 });
}
region.addEventListener('change', update);
grade.addEventListener('change', update);
document.querySelectorAll('.locate').forEach(button => button.addEventListener('click', () => {
  const marker = markers.get(Number(button.dataset.id));
  if (!marker) return;
  map.setView(marker.getLatLng(), Math.max(map.getZoom(), 9));
  marker.openPopup();
  mapElement.scrollIntoView({ block: 'center' });
}));
update();
