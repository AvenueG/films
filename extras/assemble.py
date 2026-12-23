"""Build public project pages alongside the film editor's unchanged source."""
from pathlib import Path
import base64
import re
import shutil
import sys

root = Path(__file__).parent
output = Path(sys.argv[1])
for name in ('booktalk','hommies'):
    folder = output / name
    folder.mkdir(exist_ok=True)
    shutil.copyfile(root / (name+'.html'),folder/'index.html')
    shutil.copyfile(root/'demo.css',folder/'demo.css')
player=output/'booktalk'/'index.html'
clips=['data:audio/mpeg;base64,'+base64.b64encode((root/'audio'/f'{n}.mp3').read_bytes()).decode() for n in range(4)]
script=(root/'audio'/'cues.js').read_text()+'const clips='+repr(clips)+';'
player.write_text(player.read_text().replace('<script src="cues.js"></script>', '<script>'+script+'</script>'))
shutil.copyfile(root/'resume.pdf',output/'resume.pdf')
home = output/'index.html'
page = home.read_text(encoding='utf-8')
if 'id="career"' in page:
    sys.exit(0)
cards = '''<article><div class="tag">AI 阅读工具</div><h3>BookTalk</h3>
<p class="story">厚书翻不开，我就先听一段。BookTalk 把章节变成双人播客。听到好奇的地方，可以打断主持人，听完回答再接着听。</p>
<div class="actions"><a class="play" href="booktalk/">听一段，插一句</a><a class="excerpt" href="https://github.com/AvenueG/booktalk">源码 ↗</a></div></article>
<article><div class="tag">租房服务工具</div><h3>Hommies</h3>
<p class="story">我把选房流程拆成筛选规则。工具先排除隔板间和失效链接，再生成英文清单，请中介核实房态和卫浴安排。</p>
<div class="actions"><a class="play" href="hommies/">用模拟房源试选</a></div></article>'''
anchor = '<section id="set">'
if 'id="products"' in page:
    # Preserve the separate Tonos card and its player when added by the film editor.
    page,n = re.subn(r'<article[^>]*>(?:(?!</article>).)*?<h3>BookTalk</h3>.*?</article>',lambda _:cards,page,count=1,flags=re.S)
    assert n == 1, 'Review changed product layout'
else:
    assert anchor in page
    page=page.replace(anchor,'<section id="products"><h2>产品演示</h2><div class="grid">'+cards+'</div></section>'+anchor,1)
    page=page.replace('<a href="#set">幕后</a>','<a href="#products">产品</a><a href="#set">幕后</a>',1)
career='''<section id="career"><h2>商业项目</h2><div class="grid">
<article><div class="tag">HOMMIES　 /　 联合创始人</div><h3>让新生从校名开始找房</h3>
<p class="story">新生知道学校在哪，却叫不出附近小区的名字。我按 NUS、NTU 两个校区写小区测评。两人团队没投广告，成交 10 单，我都跟进到签约。其中 7 单来自小红书，3 单来自学生会渠道。</p>
<p class="meta">选房工具在这批成交后开发，已用于交付 7 份房源资料。</p></article>
<article><div class="tag">轻丛科技　 /　 抖音短视频编导</div><h3>汽车贴膜品牌和创始人账号</h3>
<p class="story">我负责两个账号的选题、出镜、拍摄和剪辑，每周制作 3 条视频。我根据完播率和互动表现给出投放建议，由创始人决定是否投放。</p>
<p class="meta">任职期间，主号粉丝从 3,000 增至 21,000，含付费推广。</p></article></div></section>
<section id="about"><div class="tag">关于我　 /　 FRED LIAO</div><h3>廖梓宏</h3>
<p class="story">我在北师香港浸会大学读影视学，后来在新加坡国立大学读风险创业硕士。我执导过四部短片，也做过品牌短视频和留学生租房服务。现在我用 AI 辅助开发，把自己在阅读和工作中反复遇到的问题做成工具。</p>
<div class="actions"><a class="excerpt" href="resume.pdf" download="廖梓宏-公开简历.pdf">下载公开简历 PDF ↓</a></div></section>'''
page=page.replace(anchor,career+anchor,1).replace('</nav>','<a href="#about">关于</a></nav>',1)
page=page.replace('</style>','</style><style>nav{gap:clamp(9px,3vw,24px)}@media(max-width:440px){nav{font-size:13px}header small{display:none}}#products .actions a.play{display:inline-block;font-size:15px}#career h3{font-size:clamp(21px,2.3vw,32px)}</style>',1)
home.write_text(page,encoding='utf-8')
