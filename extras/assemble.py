"""Build public project pages alongside the film editor's unchanged source."""
from pathlib import Path
import re
import shutil
import sys

root = Path(__file__).parent
output = Path(sys.argv[1])
for name in ('reading', 'source', 'delivery'):
    shutil.copyfile(root / (name+'.webp'), output / (name+'.webp'))
# Keep previously shared addresses useful without publishing either simulator.
for name in ('booktalk', 'hommies'):
    folder = output / name
    folder.mkdir(exist_ok=True)
    (folder/'index.html').write_text(
        f'<!doctype html><html lang="zh-CN"><meta charset="utf-8">'
        f'<meta http-equiv="refresh" content="0;url=../#{name}">'
        f'<title>项目案例</title><a href="../#{name}">查看项目案例</a></html>',
        encoding='utf-8')
shutil.copyfile(root/'public-cv.pdf',output/'resume.pdf')
home = output/'index.html'
page = home.read_text(encoding='utf-8')
if 'id="career"' in page:
    sys.exit(0)
cards = '''<article id="booktalk" class="case"><div class="tag">BOOKTALK　 /　 个人阅读工具</div>
<h3>BookTalk</h3><div class="meta">产品设计与 AI 辅助开发 · 2026 年 10 月起</div>
<h4>听到感兴趣的地方，能不能插一句？</h4>
<p>读《埃隆·马斯克传》时，我喜欢先从一个感兴趣的问题入手。我让两位 AI 主播聊起书里的章节。听到感兴趣的地方，我可以用语音打断，听完回答再接着听。切回文字对话，还能围绕同一段原文继续追问。</p>
<h4>回答里的细节，书里怎么写？</h4>
<p>最初，点回答里的引用编号没有反应。我把核对原文分成两步。点编号就能在对话里预览原句，想读前后文时，再从来源跳到对应章节。</p>
<figure><a href="source.webp"><img loading="lazy" src="source.webp" alt="BookTalk 对话中的编号和原文预览弹窗"></a><figcaption>我的阅读记录 · 点引用编号 [2] 后的原文预览</figcaption></figure>
<details><summary>查看手电筒模式的前后对比</summary><p>为了聚焦当前行，我让光带跟着指针移动，压暗周围的文字。这个模式目前只做过个人试用。</p>
<figure><a href="reading.webp"><img loading="lazy" src="reading.webp" alt="左侧普通阅读，右侧光带聚焦当前行"></a><figcaption>左为普通阅读，右为手电筒模式</figcaption></figure></details>
<a class="excerpt" href="https://github.com/AvenueG/booktalk">查看 BookTalk 源码 ↗</a></article>
<article id="hommies" class="case"><div class="tag">HOMMIES　 /　 新加坡租房服务</div>
<h3>Hommies</h3><div class="meta">联合创始人 · 业务规则梳理与 AI 辅助开发</div>
<h4>一张卫浴照片，能证明租客可以独用吗？</h4>
<p>工具曾把卫浴照片的说明写错。照片能看出装修，却看不出几个人共用。我要求工具支持逐张改写图注，再请持牌中介确认卫浴安排。</p>
<h4>从逐套找图到批量整理资料</h4>
<p>我逐项核对了 9 条选房规则。工具先排除隔板间、租期不足三个月的房源和失效链接，再按发送记录去重。中介核实房态后，我逐张检查照片和说明。</p>
<figure><a href="delivery.webp"><img loading="lazy" src="delivery.webp" alt="Twin VEW 租客资料的四个页面"></a><figcaption>Twin VEW 交付样本 · 租金与面积、房间照片、通勤、租期与流程</figcaption></figure>
<h4>交付后发生了什么？</h4><p>截至 2026 年 12 月，我已发出 7 份四页 PDF 和配套手机长图。该批有 3 位客户看房，尚未成交。团队此前的 10 单成交发生在工具投入使用前。</p></article>'''
page=page.replace('<h2>产品项目</h2>', '<h2>项目案例</h2>')
page=page.replace('2022 Makizhmithran 国际电影节 · 最佳学生短片</div>', '2022 Makizhmithran 国际电影节 · 最佳学生短片奖</div><div class="award">ATX Short Film Showcase · 荣誉表彰（Honorable Mention）</div>',1)
page=page.replace('新加坡国立大学的创业硕士生谈起','受新加坡国立大学授课教授邀请，我执导了这部英文课程纪实短片。创业硕士生谈起',1)
anchor = '<section id="set">'
if 'id="products"' in page:
    # Preserve the separate Tonos card and its player when added by the film editor.
    page,n = re.subn(r'<article[^>]*>(?:(?!</article>).)*?<h3>BookTalk</h3>.*?</article>',lambda _:cards,page,count=1,flags=re.S)
    assert n == 1, 'Review changed product layout'
else:
    assert anchor in page
    page=page.replace(anchor,'<section id="products"><h2>项目案例</h2><div class="grid">'+cards+'</div></section>'+anchor,1)
    page=page.replace('<a href="#set">幕后</a>','<a href="#products">产品</a><a href="#set">幕后</a>',1)
career='''<section id="career"><h2>商业项目</h2><div class="grid">
<article><div class="tag">HOMMIES　 /　 联合创始人</div><h3>让新生从校名开始找房</h3>
<p class="story">新生熟悉校名，却未必知道附近有哪些小区。我按 NUS、NTU 两个校区写小区测评。两人团队没投广告，成交 10 单，我都跟进到签约。其中 7 单来自小红书，3 单来自学生会渠道。</p>
<p class="story">一位学生晚间看房时，因小区活动声放弃了原来的选择。我建议他找作息相近的室友合租。我们把居住密度和夜间噪音纳入筛选，最终他们签下一套两房两卫的公寓，整套月租 S$4,500。</p></article>
<article><div class="tag">轻丛科技　 /　 抖音短视频编导</div><h3>汽车贴膜品牌和创始人账号</h3>
<p class="story">我负责两个账号的选题、出镜、拍摄和剪辑，每周制作 3 条视频。我根据完播率和互动表现给出投放建议，由创始人决定是否投放。</p>
<p class="meta">任职期间，主号粉丝从 3,000 增至 21,000，含付费推广。</p></article>
<article><div class="tag">牛车水原貌馆　 /　 宣传片</div><h3>牛车水原貌馆宣传片</h3>
<div class="meta">拍摄</div>
<p class="story">我在新加坡牛车水原貌馆工作期间，为馆方拍摄了这支宣传片。</p>
<div class="actions"><button class="play" data-id="chc" aria-label="播放牛车水原貌馆宣传片">▶　播放宣传片</button></div></article></div></section>
<section id="about"><div class="tag">关于我　 /　 FRED LIAO</div><h3>廖梓宏</h3>
<p class="story">我在北师香港浸会大学取得影视学学士学位，获一等荣誉。后来，我在新加坡国立大学攻读风险创业理学硕士。我执导过四部短片，也做过品牌短视频和留学生租房服务。现在我用 AI 辅助开发，把自己在阅读和工作中反复遇到的问题做成工具。</p>
<p class="story" style="display:flex;flex-wrap:wrap;gap:8px 28px"><span>微信　<span style="user-select:all">drivemycat</span></span><span>邮箱　<a style="color:inherit;text-decoration:underline" href="mailto:fredzhliao@163.com">fredzhliao@163.com</a></span></p>
<div class="actions"><a class="excerpt" href="resume.pdf" download="廖梓宏-公开简历.pdf">下载公开简历 PDF ↓</a></div></section>'''
page=page.replace(anchor,career+anchor,1).replace('</nav>','<a href="#about">关于</a></nav>',1)
page=page.replace('</style>','</style><style>.case{scroll-margin-top:70px;line-height:1.8;color:#ddd8cf}.case h4{font-size:19px;color:#fff7ec;margin:26px 0 6px}.case p{margin:0 0 16px}.case figure{margin:20px 0}.case img{width:100%;display:block;border-radius:6px}.case figcaption{font-size:13px;color:#c3bdb4;margin-top:8px}.case details{margin:20px 0;border-block:1px solid #444}.case summary{padding:12px 0;cursor:pointer;color:#ffb699}#booktalk>figure img{max-width:420px}nav{gap:clamp(9px,3vw,24px)}@media(max-width:440px){nav{font-size:13px}header small{display:none}}#products .actions a.play{display:inline-block;font-size:15px}#career h3{font-size:clamp(21px,2.3vw,32px)}</style>',1)
# Use photographs from the project archive without changing film sources.
shutil.copytree(root/'photos', output/'photos', dirs_exist_ok=True)

def place(marker, replacement):
    global page
    assert page.count(marker)==1, marker
    page=page.replace(marker,replacement,1)

def photo(name, caption):
    return (f'<figure class="field-photo"><a href="photos/{name}.webp">'
            f'<img loading="lazy" src="photos/{name}.webp" alt="{caption}"></a>'
            f'<figcaption>{caption}</figcaption></figure>')

place('src="reflection.jpg" alt="《饭气攻心》成片画面"',
      'src="photos/dinner-set.webp" alt="《饭气攻心》拍摄现场，导演与演员在餐桌旁"')
for key, pictures in [
    ('tonos', '<div class="field-pair">'+photo('crunchy','Crunchy Teeth · 走访合影')+
              photo('tonos-final','Tonos · 课程结项汇报合影')+'</div>'),
    ('chc', photo('heritage','新加坡牛车水原貌馆 · 团队合影')),
    ('journey', photo('agile','Agile Venture Leadership · 课堂合影'))
]:
    marker='data-id="journey" data-clip' if key=='journey' else f'data-id="{key}" aria-label="播放'
    assert page.count(marker)==1
    pos=page.index('</article>', page.index(marker))
    page=page[:pos]+pictures+page[pos:]
place('</style><style>.case', '''</style><style>
.field-photo{margin:24px 0 0;min-width:0}
.field-photo a,.field-photo img{display:block;width:100%}
.field-photo figcaption{margin-top:10px;color:#cbc5bc;font-size:14px;line-height:1.6}
.field-pair{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.field-pair img{aspect-ratio:4/3;object-fit:contain;background:#171815}
.doc .field-photo{grid-column:1/-1;margin:24px auto 0;max-width:860px}
.field-photo:has(img[src*="heritage"]){max-width:420px}
.stills img:last-child{object-position:center 20%}
@media(max-width:680px){.field-pair{grid-template-columns:1fr;gap:0}.field-pair img{aspect-ratio:auto}.stills img:last-child{aspect-ratio:auto}}
.case''')
home.write_text(page,encoding='utf-8')
