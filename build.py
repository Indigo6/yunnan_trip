from pathlib import Path
from html import escape
import json,re
root=Path(__file__).parent
groups={}
items=[]
for line in (root/'candidates.tsv').read_text(encoding='utf-8-sig').splitlines():
    parts=line.split('|')
    if len(parts)==2:
        group,label=parts
        groups[group]=label
    else:
        name,lat,lon,hub,why,time,access,season,grade=parts
        items.append(dict(id=len(items)+1, group=group,name=name,lat=float(lat),lon=float(lon),hub=hub,why=why,time=time,access=access,season=season,grade=grade))
def write(path,content):
    (root/path).write_text(content,encoding='utf-8')
def page(title,body,base='',scripts=''):
    return f'<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title><link rel="stylesheet" href="{base}style.css">{scripts}<header><nav><a href="{base}index.html">云南选点</a><a href="{base}research.md">研究底稿</a></nav></header>{body}<footer>云南旅行选点 · 2026 年 11 月 29 日</footer></html>'
def card(p):
    return f'<article id="spot-{p["id"]}" data-group="{p["group"]}" data-grade="{p["grade"]}"><small>{groups[p["group"]]} · {p["grade"]}</small><h3><a href="spots/{p["id"]}.html">{p["name"]}</a></h3><p>{p["why"]}</p><p class="meta">{p["hub"]} · 建议留 {p["time"]}</p><button class="locate" data-id="{p["id"]}">地图定位</button></article>'
sources={
4:('大理市政府 · 洱海生态廊道','https://www.yndali.gov.cn/dlsrmzf/c106724/pc/content/1983764619263578112/content_1983764619263578112.html'),
7:('UNESCO · 丽江古城','https://whc.unesco.org/en/list/811/'),
8:('丽江玉龙旅游公告','https://epaper.cs.com.cn/zgzqb/html/2026-03/24/nw.D110000zgzqb_20260324_1-B048.htm'),
9:('香格里拉虎跳峡景区','https://www.xgllhtx.cn/?lang=zh_CN'),
14:('UNESCO · 红河哈尼梯田','https://whc.unesco.org/en/list/1111'),
17:('中科院植物园 · 入园须知','https://xtbg.ac.cn/2022/ykfw/ryxz/'),
18:('UNESCO · 景迈山资料','https://whc.unesco.org/document/198091'),
21:('云南省交通运输厅 · 怒江峡谷','https://jtyst.yn.gov.cn/xyxw/202601/t20260105_3431033.html'),
22:('云南省农业农村厅 · 2026 马街花情','https://nync.yn.gov.cn/html/2026/zhoushilianbo-new_0225/1424638.html')}
# IDs below follow the source table order.


deep={
4:'龙龛—才村适合把湖面与骑行放在一起。喜洲的价值主要是民居和田间停留。只有半天时先选一个体验，拒绝绕湖的长接驳。',
8:'优先比较冰川公园、云杉坪与只看蓝月谷三种投入。想获得近距离高山体验才值得把风、票和海拔作为专门约束，白沙是较低投入的替代。',
9:'上虎跳偏站点式观景。高路徒步对天气、体力、开放路段和行李转运另有要求。当天既要转场又要走高路时，先核接车和退出点。',
14:'多依树和坝达给不同方向的层次，阿者科更偏村寨与梯田关系。两篇小红书正文均把新街与南沙区分开，进山后依赖当地车辆，但费用不同。评论也有没拼到车、因担心返程取消坝达的实例。若核心是清晨水面，优先住多依树步行圈，先确认傍晚返程。山路与雾可能吞掉多个观景点的时间。',
17:'西区适合专类园和低强度游览，东区适合想看雨林与绿石林的人。官方列西门和吊桥为游客入口，东门为工作通道。时间短时集中一片，景洪往返另算。',
18:'如果只想喝茶，普洱城区更易安排。如果目标是看古茶林与村落之间的关系，再把进山和一至两晚纳入成本。住处和想看的村寨优先配对。',
22:'油菜花是是否值得绕行的主变量。2026年2月25日的马街实况只覆盖马街，和金鸡峰不同片区，出发前查两处自己的花情与天气。'}
(root/'spots').mkdir(exist_ok=True)
for p in items:
    sid=p['id']
    source,url=sources.get(sid,('文旅部 · 云南乡村旅游线路','https://zhuanti.mct.gov.cn/yn.html'))
    if sid==8:
        photo='<figure><img src="../snow-mountain.webp" alt="从丽江眺望玉龙雪山"><figcaption>原仓库收录 · 从丽江眺望玉龙雪山</figcaption></figure>'
    else:
        photo=''
    detail=f'<p>{deep[sid]}</p>' if sid in deep else ''
    body=f'<main class="detail"><a href="../index.html#spot-{sid}">← 返回候选列表</a><p class="kicker">{groups[p["group"]]} · {p["grade"]}</p><h1>{p["name"]}</h1><p class="lead">{p["why"]}</p>{photo}<section><h2>值不值得留时间</h2>{detail}<p>建议留 {p["time"]}。{p["season"]}。</p></section><section><h2>从哪里进出</h2><p>参考枢纽为 {p["hub"]}。{p["access"]}。</p><p>实际班次、开放和价格按出行日再核。</p></section><section><h2>资料与现场图</h2><p><a href="{url}">{source}</a></p><p><a href="../research.md">核验范围和调研记录</a></p></section></main>'
    write(f'spots/{sid}.html',page(p['name']+' · 云南选点',body,'../'))
options=''.join(f'<option value="{key}">{label}</option>' for key,label in groups.items())
cover=re.search(r'data:image/webp;base64,([A-Za-z0-9+/=]+)',(root/'legacy-itinerary.html').read_text(encoding='utf-8'))
import base64
(root/'snow-mountain.webp').write_bytes(base64.b64decode(cover[1]))
scripts='<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"><script defer src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script><script defer src="map.js"></script>'
body=f'''<main><section class="hero"><div><p class="kicker">云南旅行研究</p><h1>云南去哪儿</h1><p class="lead">按片区比较风景、季节与交通成本，挑出值得为它留时间的地方。</p><a class="primary" href="#selection">查看候选地图</a></div><figure><img src="snow-mountain.webp" alt="从丽江眺望玉龙雪山"><figcaption>从丽江眺望玉龙雪山</figcaption></figure></section>
<section class="choices"><h2>先比较这几种取舍</h2><ul><li><strong>湖边慢走</strong> 洱海西岸重骑行与村落，抚仙湖适合昆明周边留白，泸沽湖需要留公路和过夜时间。</li><li><strong>雪山和高原</strong> 玉龙雪山看索道与风，飞来寺看能见度和公路投入，独克宗适合减少当天活动量。</li><li><strong>雨林、茶村或梯田</strong> 版纳植物园易按半天或一天取舍，景迈山与元阳更依赖末段接驳和过夜。</li></ul></section>
<section id="selection"><h2>候选地图</h2><p>点位用于比较地理位置。景区实际入口与上车点按出行日复核。住区和交通枢纽见对应地点。</p><div class="filters"><label>片区 <select id="region"><option value="">全部片区</option>{options}</select></label><label>选点判断 <select id="grade"><option value="">全部</option><option>专程</option><option>顺路</option><option>看条件</option></select></label><output id="count" aria-live="polite">{len(items)} 个候选</output></div><div id="map" aria-label="云南候选地图"><p>底图未载入时可以直接浏览下方候选列表。</p></div><div class="cards">{''.join(map(card,items))}</div></section><p><a href="legacy-itinerary.html">原仓库 6／8／10 日草案</a></p></main>'''
write('index.html',page('云南去哪儿 · 选点地图',body,scripts=scripts))
write('map.js','const points = '+json.dumps(items,ensure_ascii=False)+';\n'+(root/'map.template.js').read_text(encoding='utf-8-sig'))
