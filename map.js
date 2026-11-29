const points = [{"id": 1, "group": "center", "name": "翠湖与昆明老城", "lat": 25.049, "lon": 102.702, "hub": "昆明站／昆明南站", "why": "翠湖、街巷和馆舍，适合抵达日或中转留白", "time": "半天", "access": "市内轨道+步行，按进出站选住区", "season": "冬季观鸟为加分项", "grade": "顺路"}, {"id": 2, "group": "center", "name": "石林", "lat": 24.82, "lon": 103.323, "hub": "石林西站／昆明", "why": "喀斯特石峰，适合想看地貌的人", "time": "半天至一天", "access": "接驳到景区入口，别把高铁站当入口", "season": "阴天仍可看石峰", "grade": "顺路"}, {"id": 3, "group": "center", "name": "抚仙湖", "lat": 24.56, "lon": 102.903, "hub": "昆明南站／澄江", "why": "开阔湖面，适合想把节奏放慢的人", "time": "半天至一天", "access": "北岸与西岸选一侧，住澄江或已选岸段", "season": "靠能见度和风，和洱海二选一也合理", "grade": "看条件"}, {"id": 4, "group": "northwest", "name": "洱海西岸", "lat": 25.706, "lon": 100.198, "hub": "大理站", "why": "龙龛至才村骑行，湖面和村落可组合", "time": "半天至一天", "access": "住大理古城外围，接驳到廊道入口", "season": "大风改村落与短步行", "grade": "专程"}, {"id": 5, "group": "northwest", "name": "喜洲", "lat": 25.856, "lon": 100.127, "hub": "大理站", "why": "白族民居和田间步行", "time": "半天", "access": "和西岸联动，跨片区额外安排车", "season": "田间景色随作物阶段变化", "grade": "顺路"}, {"id": 6, "group": "northwest", "name": "沙溪", "lat": 26.319, "lon": 99.85, "hub": "剑川／大理／丽江", "why": "寺登街、桥与河谷，适合慢逛和过夜", "time": "一晚起", "access": "先到剑川或核查直达车，住寺登街步行圈", "season": "全年可比较，雨天减少乡野段", "grade": "看条件"}, {"id": 7, "group": "northwest", "name": "丽江古城", "lat": 26.873, "lon": 100.235, "hub": "丽江站", "why": "大研看古城水系，白沙与束河是不同聚落", "time": "半天至一天", "access": "住大研外围便于拖行李，白沙加接驳", "season": "阴雨可缩小步行范围", "grade": "顺路"}, {"id": 8, "group": "northwest", "name": "玉龙雪山", "lat": 27.098, "lon": 100.258, "hub": "丽江城区", "why": "近距离雪山、索道和蓝月谷", "time": "一天", "access": "先查景区入口、索道票种与换乘；以丽江为住宿基地", "season": "看风、云和运营，高海拔影响游览方式", "grade": "专程"}, {"id": 9, "group": "northwest", "name": "虎跳峡", "lat": 27.188, "lon": 100.108, "hub": "丽江／香格里拉", "why": "上虎跳观景和高路徒步是两种投入", "time": "半天／徒步另留", "access": "景区和徒步分别核实入口与返程接车", "season": "雨后优先查路况及步道公告", "grade": "看条件"}, {"id": 10, "group": "northwest", "name": "独克宗与松赞林", "lat": 27.817, "lon": 99.707, "hub": "香格里拉站", "why": "古城慢走和藏传佛教建筑", "time": "一天", "access": "住独克宗外围，松赞林另接驳", "season": "刚到高海拔可只走短段", "grade": "顺路"}, {"id": 11, "group": "northwest", "name": "梅里雪山飞来寺", "lat": 28.432, "lon": 98.866, "hub": "香格里拉／德钦", "why": "远眺雪山，适合愿意等能见度的人", "time": "至少一晚", "access": "德钦公路转场，住飞来寺可少一次清晨接驳", "season": "云量决定观景回报，日照金山有不确定性", "grade": "看条件"}, {"id": 12, "group": "northwest", "name": "泸沽湖", "lat": 27.706, "lon": 100.774, "hub": "丽江／宁蒗", "why": "湖岸村落，和洱海的体验有部分重合", "time": "至少一晚", "access": "从丽江走公路；先选湖岸住宿区再核接驳", "season": "短假期优先在两个湖区中取舍", "grade": "看条件"}, {"id": 13, "group": "south", "name": "建水古城与团山", "lat": 23.618, "lon": 102.826, "hub": "建水站", "why": "老城、米轨与团山民居可拆开取舍", "time": "一天", "access": "住古城，团山接驳或查米轨运营", "season": "阴天仍有古建和饮食", "grade": "专程"}, {"id": 14, "group": "south", "name": "元阳哈尼梯田", "lat": 23.123, "lon": 102.788, "hub": "元阳新街／建水", "why": "多依树、坝达及村寨，不同坡面看的是不同层次", "time": "一至两晚", "access": "公路上山，住新街或选好的观景片区；跨点往返要核车", "season": "水面、稻色与云雾条件分别核对", "grade": "专程"}, {"id": 15, "group": "south", "name": "蒙自碧色寨", "lat": 23.448, "lon": 103.468, "hub": "蒙自站", "why": "滇越铁路遗迹，适合历史主题", "time": "半天", "access": "从蒙自城区接驳，和建水米轨比较后取舍", "season": "对能见度依赖较低", "grade": "顺路"}, {"id": 16, "group": "tropical", "name": "景洪与傣族村寨", "lat": 22.006, "lon": 100.797, "hub": "西双版纳站", "why": "用雨林植物与村寨体验替代重复逛商业街", "time": "一天", "access": "住景洪，村寨另核公交或车程", "season": "湿热和降雨影响户外时长", "grade": "顺路"}, {"id": 17, "group": "tropical", "name": "中科院版纳植物园", "lat": 21.918, "lon": 101.251, "hub": "景洪／勐仑", "why": "西区专类园与东区雨林是不同体验", "time": "半天至一天", "access": "景洪到勐仑；核对西门或吊桥入口，东门是工作通道", "season": "热雨天气缩短跨区步行", "grade": "专程"}, {"id": 18, "group": "tropical", "name": "景迈山", "lat": 22.178, "lon": 100.023, "hub": "澜沧／景洪", "why": "古茶林、茶村和坡地聚落", "time": "一至两晚", "access": "山区车程单算，古茶林与住宿村落提前配对", "season": "看云海要留机动，茶文化可全年考虑", "grade": "专程"}, {"id": 19, "group": "west", "name": "腾冲和顺", "lat": 25.013, "lon": 98.454, "hub": "腾冲／保山站", "why": "侨乡古镇，和热海可组成完整主题", "time": "半天至一天", "access": "住和顺慢逛，或住腾冲城区方便换车", "season": "全年候选，银杏季与古镇体验分别看", "grade": "专程"}, {"id": 20, "group": "west", "name": "腾冲热海", "lat": 24.95, "lon": 98.432, "hub": "腾冲城区", "why": "地热景观与温泉可分开决策", "time": "半天", "access": "城区再接驳景区，核门票涵盖范围", "season": "雨天核栈道与游览条件", "grade": "顺路"}, {"id": 21, "group": "west", "name": "丙中洛", "lat": 28.023, "lon": 98.631, "hub": "六库／贡山", "why": "怒江峡谷、河湾与村落靠公路串联", "time": "多日走廊", "access": "先解决返程与落脚点，山路耗时单算", "season": "雨雪季关注道路公告", "grade": "看条件"}, {"id": 22, "group": "east", "name": "罗平油菜花", "lat": 24.891, "lon": 104.408, "hub": "罗平站", "why": "峰丛间连片油菜花，可比较金鸡峰和梯田", "time": "一天", "access": "县城到观景点另接驳；住县城便于调车", "season": "春花期按当季花情复查", "grade": "看条件"}, {"id": 23, "group": "east", "name": "普者黑", "lat": 24.106, "lon": 104.1, "hub": "普者黑站／丘北", "why": "峰林、水面与村落，可选步行或水上游览", "time": "一天至一晚", "access": "站到景区或住宿村另接驳", "season": "想看荷花时按当年花期判断", "grade": "专程"}, {"id": 24, "group": "east", "name": "弥勒", "lat": 24.407, "lon": 103.443, "hub": "弥勒站", "why": "温泉、轻度休闲与建筑景观", "time": "半天至一天", "access": "选城区温泉住宿或景区，分别核到站接驳", "season": "适合需要轻松停留的行程", "grade": "顺路"}];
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
