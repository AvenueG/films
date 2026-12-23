"""Add the static reading demo to the published copy, preserving the film editor's source."""
from pathlib import Path
from html import escape
import re
import sys

output = Path(sys.argv[1])
home = output / "index.html"
page = home.read_text(encoding="utf-8")
reader = Path(__file__).with_name("booktalk.html").read_text(encoding="utf-8")
folder = output / "booktalk"
folder.mkdir(exist_ok=True)
(folder / "index.html").write_text(reader, encoding="utf-8")

# A version of the home page with an embedded demo already has its own button.
if 'id="bt-reader-demo"' in page or 'id="bt-launch"' in page:
    print("Keeping existing BookTalk demo")
    sys.exit(0)

repo = "https://github.com/AvenueG/booktalk"
if repo.lower() not in page.lower():
    if '<section id="set">' not in page or 'id="products"' in page or 'BookTalk' in page:
        print("Custom layout detected, retaining home page and publishing standalone demo")
        sys.exit(0)
    section = '''<section id="products"><div class="tag">产品项目　 /　 PRODUCT</div>
<article class="reader-card"><div><h2>BookTalk</h2><div class="meta">个人阅读工具　 /　 产品设计与 AI 辅助开发</div>
<p class="story">读到 AI 的回答，想核对书里究竟怎么说？点引用编号看原句，再从来源跳回章节，读一读前后文。</p>
<div class="actions"><a class="excerpt" href="https://github.com/AvenueG/booktalk" target="_blank" rel="noopener noreferrer">GitHub 仓库 ↗</a></div></div>
<div class="sample" aria-label="《散场之后》虚构样文"><small>散场之后　 /　 问答示例</small>
<p>父亲为什么不直接开大灯？</p>
<div>父亲留的字说明，他想让老人先看清票上的字。 <button type="button" id="sample-cite" aria-label="预览样文引用 2">[2]</button></div>
<blockquote id="sample-quote" hidden>“每周四最后一场，等她看清票上的字，再开大灯。”<br>—— 第三章 · 拆灯的早晨</blockquote></div></article></section>'''
    page = page.replace('<section id="set">', section+'<section id="set">',1)
    page = page.replace('<a href="#set">幕后</a>', '<a href="#products">产品</a><a href="#set">幕后</a>',1)

pattern = r"""<a\b[^>]*href=["']https://github\.com/AvenueG/booktalk/?["'][^>]*>"""
match = re.search(pattern, page, re.I)
if not match:
    print("No matching repository link, keeping the existing layout")
    sys.exit(0)
trigger = '<button type="button" class="play" id="bt-launch">体验引用问答</button>'
page = page[:match.start()] + trigger + match.group().replace('class="play"','class="excerpt"') + page[match.end():]
addition = """
<style>
.reader-card{display:grid;grid-template-columns:1fr 1fr;gap:5vw;align-items:center;margin-top:20px}
.reader-card h2{font:44px Georgia;margin-bottom:10px}
.sample{border-radius:5px;background:#f7f4ed;color:#252722;padding:clamp(20px,3vw,38px);line-height:1.7}
.sample small{color:#73644a}.sample p{font-size:clamp(18px,1.6vw,26px);font-weight:bold}
#sample-cite{color:#085fa8;padding:6px 9px;background:#e4ecf6;border-radius:5px}
#sample-quote{font-size:14px;margin:12px 0 0;border-left:2px solid #c8ad7e;padding-left:14px}
#bt-reader-demo{padding:0;background:#fff;color:#142236;max-width:98vw;width:min(1200px,98vw);border-radius:12px;max-height:96dvh}
#bt-reader-demo form{display:flex;align-items:center;justify-content:space-between;padding:4px 16px;font:14px system-ui;border-bottom:1px solid #eee}
#bt-reader-demo button{color:#075eb9;min-height:40px}
#bt-reader-demo iframe{display:block;width:100%;height:80vh;height:calc(92dvh - 50px);border:none}
#products .actions{flex-wrap:wrap;gap:15px}#products a{font-size:14px}
@media(max-width:760px){.reader-card{grid-template-columns:1fr;gap:24px}.reader-card h2{font-size:34px}}
</style>
<dialog id="bt-reader-demo" aria-label="BookTalk 预设互动演示"><form method="dialog"><strong>引用问答演示</strong><button>关闭 ✕</button></form>
<iframe loading="lazy" title="BookTalk 阅读问答" srcdoc="READER_HTML"></iframe></dialog>
<script>
document.getElementById('bt-launch').onclick=()=>document.getElementById('bt-reader-demo').showModal();
const sampleCite=document.getElementById('sample-cite');
if(sampleCite){
 sampleCite.setAttribute('aria-expanded','false');
 sampleCite.onclick=()=>{const quote=document.getElementById('sample-quote');quote.hidden=!quote.hidden;sampleCite.setAttribute('aria-expanded',String(!quote.hidden))};
}
</script>
""".replace("READER_HTML",escape(reader,quote=True))
end = "</body>" if "</body>" in page else "</html>"
if page.count(end)!=1:
    raise ValueError("Unexpected document boundary")
page = page.replace(end,addition+end)
if page.count('id="bt-launch"')!=1:
    raise ValueError("Duplicate reader controls")
home.write_text(page,encoding="utf-8")
