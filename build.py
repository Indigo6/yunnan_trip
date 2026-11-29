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


sources.update({
    25: ('云南省林草局 · 大山包', 'https://lcj.yn.gov.cn/html/2026/zdlyxxgkqt_0525/76591.html'),
    26: ('云南宣传 · 昭通取景手册', 'https://www.ynxc.gov.cn/uploadfile/s61/2024/0419/20240419093607213.pdf'),
    27: ('云南省林草局 · 大海草山', 'https://lcj.yn.gov.cn/html/2026/zuixindongtai_0529/76617.html'),
    28: ('文旅部 · 芒市旅游示范区', 'https://www.mct.gov.cn/wlbphone/wlbydd/xxfb/qglb/yn/202005/t20200519_853418.html'),
    29: ('云南文旅厅 · A级景区名录', 'https://dct.yn.gov.cn/ggfw/wldt/202510/P020251023702702006221.pdf'),
    30: ('临沧市宣传部 · 翁丁与滇红', 'https://www.ynxc.gov.cn/html/2026/ggzslm_0615/3034710.html'),
    31: ('临沧市宣传部 · 翁丁与滇红', 'https://www.ynxc.gov.cn/html/2026/ggzslm_0615/3034710.html'),
    32: ('元谋县政府 · 景区简介', 'https://yncxym.gov.cn/info/2333/42874.htm'),
    33: ('云南景区汇总 · 玉溪', 'https://www.huamei.org.cn/yunnan/2023/01/29/1915.html'),
    34: ('云南文旅规划 · 建水—石屏', 'https://swt.yn.gov.cn/gzdt/zwwj/szfwj/202205/t20220530_1896729.html'),
})
from hashlib import md5
from urllib.parse import quote

photo_records = json.loads((root/'photo-research.json').read_text(encoding='utf-8'))
photos = {}
for key, image in photo_records.items():
    sid = int(key)
    photos[sid] = [dict(url=image['local'], title=image['title'].removeprefix('File:'),
                        author=re.sub('<[^>]+>', '', image['artist']), license=image['license'],
                        source=image['source'], license_url='https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia')]
    for extra in image.get('gallery', []):
        photos[sid].append(dict(url=extra['local'], title=extra['title'].removeprefix('File:'),
                                author=extra['artist'], license=extra['license'],
                                source=extra['source'], license_url='https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia'))

deep={
4:'龙龛—才村适合把湖面与骑行放在一起。喜洲的价值主要是民居和田间停留。只有半天时先选一个体验，拒绝绕湖的长接驳。',
8:'冰川公园、云杉坪与蓝月谷的索道、排队和海拔投入不同。2026 年 11 月 29 日一位公交出行游客记录了先云杉坪、再蓝月谷、最后冰川公园的走法。其大索道下站仍排了约 40 分钟，返程索道也预留了排队。此为淡季单次经历，实际游览顺序应以预约时段、风力和当日运营为准。想降低海拔与票务约束，可优先比较云杉坪和蓝月谷。',
9:'上虎跳偏站点式观景。高路徒步对天气、体力、开放路段和行李转运另有要求。当天既要转场又要走高路时，先核接车和退出点。',
14:'多依树和坝达给不同方向的层次，阿者科更偏村寨与梯田关系。两篇小红书正文均把新街与南沙区分开，进山后依赖当地车辆，但费用不同。评论也有没拼到车、因担心返程取消坝达的实例。若核心是清晨水面，优先住多依树步行圈，先确认傍晚返程。山路与雾可能吞掉多个观景点的时间。',
17:'西区适合专类园和低强度游览，东区适合想看雨林与绿石林的人。官方列西门和吊桥为游客入口，东门为工作通道。时间短时集中一片，景洪往返另算。',
18:'如果只想喝茶，普洱城区更易安排。如果目标是看古茶林与村落之间的关系，再把进山和一至两晚纳入成本。住处和想看的村寨优先配对。',
22:'油菜花是是否值得绕行的主变量。2026年2月25日的马街实况只覆盖马街，和金鸡峰不同片区，出发前查两处自己的花情与天气。'}
spot_details = {}
for row in (root/'spot-details.tsv').read_text(encoding='utf-8-sig').splitlines():
    name, highlights, decision = row.split('|')
    spot_details[name] = (highlights, decision)
(root/'spots').mkdir(exist_ok=True)
for p in items:
    sid=p['id']
    source,url=sources.get(sid,('文旅部 · 云南乡村旅游线路','https://zhuanti.mct.gov.cn/yn.html'))
    photo = ''
    for image in photos.get(sid, []):
        location = '../'
        credit = ''
        if image.get('source'):
            credit = f' · <a href="{image["source"]}">{image["author"]}</a> · <a href="{image["license_url"]}">{image["license"]}</a>'
        photo += f'<figure><img src="{location}{image["url"]}" alt="{image["title"]}"><figcaption>{image["title"]}{credit}</figcaption></figure>'
    highlights, decision = spot_details[p['name']]
    detail=f'<p>{deep[sid]}</p>' if sid in deep else ''
    body=f'<main class="detail"><a href="../index.html#spot-{sid}">← 返回候选列表</a><p class="kicker">{groups[p["group"]]} · {p["grade"]}</p><h1>{p["name"]}</h1><p class="lead">{p["why"]}</p>{photo}<section><h2>核心看点与分区</h2><p>{highlights}</p></section><section><h2>怎么取舍</h2><p>{decision}</p>{detail}<p>建议留 {p["time"]}。{p["season"]}。</p></section><section><h2>从哪里进出</h2><p>参考枢纽为 {p["hub"]}。{p["access"]}。</p><p>实际班次、开放和价格按出行日再核。</p></section><section><h2>资料与现场图</h2><p><a href="{url}">{source}</a></p><p><a href="../research.md">核验范围和调研记录</a></p></section></main>'
    write(f'spots/{sid}.html',page(p['name']+' · 云南选点',body,'../'))
options=''.join(f'<option value="{key}">{label}</option>' for key,label in groups.items())
cover=re.search(r'data:image/webp;base64,([A-Za-z0-9+/=]+)',(root/'legacy-itinerary.html').read_text(encoding='utf-8'))
import base64
(root/'snow-mountain.webp').write_bytes(base64.b64decode(cover[1]))
categories = {
    'snow': ('🏔️', '雪山', [8, 11]),
    'lake': ('💧', '湖泊', [3, 4, 12, 23]),
    'pass': ('🌄', '峡谷', [9, 21, 29, 33]),
    'culture': ('🏯', '人文', [1, 5, 6, 7, 10, 13, 15, 16, 18, 19, 26, 28, 30, 31, 34]),
    'pasture': ('🌿', '田园', [14, 17, 22, 25, 27]),
    'geology': ('🗿', '地质', [2, 20, 24, 32]),
}
spots = []
for p in items:
    sid = p['id']
    cat = next(key for key, (_, _, ids) in categories.items() if sid in ids)
    source, url = sources.get(sid, ('文旅部 · 云南乡村旅游线路', 'https://zhuanti.mct.gov.cn/yn.html'))
    spots.append(dict(
        id=str(sid), name=p['name'], alias=p['why'], lat=p['lat'], lng=p['lon'],
        altitude=p['time'], location=p['hub'], category=cat, categoryName=categories[cat][1],
        loop=p['group'], region=groups[p['group']], grade=p['grade'], vehicle=p['access'],
        weatherDep=p['season'], photos=photos.get(sid, []),
        core=spot_details[p['name']][0], autumn=p['season'], weather=p['season'], traffic=p['access'],
        internalTransit=deep.get(sid, spot_details[p['name']][1]),
        selectionReason=spot_details[p['name']][1],
        chengduTraffic=f'参考枢纽为 {p["hub"]}。{p["access"]}',
        source=f'<a href="{url}">{source}</a>' + (' · <a href="https://www.xiaohongshu.com/explore/6b0bb75e000000002a00eebf?xsec_token=ABl5QlC0icOr0v-3XOqkIBx_IfLE2fhZvRdSOfvJgQpoo=&xsec_source=pc_feed">11 月 29 日游客原帖</a>' if sid == 8 else '') + ' · <a href="research.md">研究底稿</a>',
    ))
hubs = [
    ['昆明站',25.018,102.722], ['大理站',25.584,100.238], ['丽江站',26.820,100.248],
    ['香格里拉站',27.848,99.648], ['建水站',23.686,102.861], ['西双版纳站',21.976,100.756],
    ['保山站',25.155,99.171], ['罗平站',24.91,104.31], ['普者黑站',24.017,104.09],
]
# Region filters use the researched candidates and hub points. No inferred route geometry.
routes = {}
data = {
    'STANDALONE_PAGES': {p['id']:f'spots/{p["id"]}.html' for p in spots},
    'SPOTS_DATA': spots,
    'HUBS': hubs,
    'ROUTES_DATA': routes,
}
script = '\n'.join(f'const {name} = {json.dumps(value,ensure_ascii=False)};' for name,value in data.items())
region_buttons = '<button class="loop-btn active" data-loop="all">全部</button>' + ''.join(
    f'<button class="loop-btn" data-loop="{key}">{label}</button>' for key,label in groups.items()
)
type_buttons = f'<button class="chip active" data-type="all">全部 ({len(items)})</button>' + ''.join(
    f'<button class="chip" data-type="{key}">{icon} {label}</button>' for key,(icon,label,_) in categories.items()
)
template = (root/'selection.template.html').read_text(encoding='utf-8')
write('index.html',template.replace('@@DATA@@',script).replace('@@REGIONS@@',region_buttons).replace('@@TYPES@@',type_buttons))
