"""The look of every page of the shop (capability pages, i1595): direction D, the one the product owner chose, kept as
one stylesheet, `CSS`, which every page links at `ADDRESS` (spec_page_shell) and the pages' server gives
(spec_page_server). The application layout, a left menu beside the page with the search box at its top right; the Inter
font where this machine has it, nothing fetched from elsewhere; the palette; and the segmented progress bar, one segment
for each item, green for delivered, blue for in a batch, grey for not started. Every page's own rules are here too, in
place of those each page's module kept: the code of a Python file (spec_page_code), a capability's requirements
(spec_page_capability), the front page (spec_page_front) and a search's (spec_page_search). A link is underlined, so told
from the text beside it by more than its colour, but in a menu or a list of links alone, which has no such text (i1828)."""

ADDRESS = "/style.css"      # the address of the stylesheet on the pages' server
TYPE = "text/css; charset=utf-8"

LAYOUT = """body{margin:0;background:#f4f5f8;color:#151a26;font:15px/1.55 Inter,system-ui,sans-serif;overflow-wrap:break-word}
a{color:#1d4ed8;text-decoration:underline}:where(nav,.files li,.code .by) a{text-decoration:none}
a:hover{text-decoration:underline}
.app{display:flex;flex-wrap:wrap;min-height:100vh}
nav.menu{flex:1 1 200px;max-width:232px;padding:24px 16px;box-sizing:border-box;display:flex;flex-direction:column;gap:4px}
nav.menu .home{font-size:17px;font-weight:700;color:#151a26;padding:0 12px 20px}
nav.menu .m{display:flex;align-items:center;gap:12px;min-height:44px;padding:0 12px;border-radius:8px;color:#4a5264;
font-weight:450}nav.menu .m:hover{background:#e8ecf5;text-decoration:none}nav.menu .m.on{font-weight:600;color:#10224f;
background:#dfe7fb}nav.menu svg{flex:none}
.page{flex:999 1 560px;min-width:0;padding:24px 32px 48px 16px;box-sizing:border-box}
.top{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:flex-end;margin-bottom:24px}
.search{display:flex;gap:8px;flex:0 1 360px}.search input{flex:1;min-width:0;box-sizing:border-box;min-height:44px;
padding:0 14px;font:inherit;border:1px solid #868da0;border-radius:8px;background:#fff}
.search button{font:inherit;font-weight:600;min-height:44px;padding:0 16px;border:0;border-radius:8px;background:#2f56d0;
color:#fff;cursor:pointer}
.sheet{max-width:52rem;background:#fff;border:1px solid #dfe2ea;border-radius:12px;padding:22px 28px 28px;box-sizing:border-box}
.sheet:has(.code){max-width:none}
@media (max-width:600px){.page{padding:16px 12px 32px}.sheet{padding:16px}nav.menu{max-width:none;flex-basis:100%}}
"""

TEXT = """header{border-bottom:1px solid #e6e8ee;margin-bottom:1.5rem;padding-bottom:.5rem}
h1{margin:0 0 .4rem;font-size:26px;line-height:1.2;letter-spacing:-.01em}h2{font-size:21px;margin:2rem 0 .6rem}
h3{font-size:16px;font-weight:600;color:#424a5c}
.kind{color:#4a5264;font-size:14px;margin:0 0 6px}
.status{display:inline-block;font-size:12px;font-weight:600;padding:1px 8px;border-radius:99px;background:#e6ecfd;
color:#1f3f9e}.whole,.status{white-space:nowrap}
table{border-collapse:collapse;margin:1rem 0;display:block;overflow-x:auto}
td,th{border:1px solid #e6e8ee;padding:.35rem .7rem;text-align:left;vertical-align:top;overflow-wrap:anywhere}
th{background:#f4f5f8;font-weight:600;color:#424a5c}
.fields{font-size:.85rem;color:#4a5264}.fields th{white-space:nowrap}
pre{background:#f4f5f8;border-radius:8px;padding:.8rem;white-space:pre-wrap;overflow-wrap:anywhere}
code{background:#f1f2f6;border-radius:4px;padding:0 .2em}
blockquote{border-left:4px solid #dfe7fb;margin-left:0;padding-left:1rem;color:#424a5c}
.back,.files{border-top:1px solid #e6e8ee;margin-top:2rem}
.bar{display:flex;gap:3px;width:100%}.bar span{flex:1;height:8px;border-radius:2px;background:#d5d9e3}
.bar .delivered{background:#2c8a4b}.bar .in-batch{background:#4f74e8}.bar .not-started{background:#d5d9e3}
.card{background:#fff;border:1px solid #dfe2ea;border-radius:12px;padding:22px 24px 24px;box-sizing:border-box}
.chip{display:inline-block;font-size:12px;font-weight:600;padding:1px 8px;border-radius:99px;background:#eef0f5;
color:#424a5c;margin-left:6px;vertical-align:2px}
"""

CODE = """.scrolled{overflow:auto;max-height:85vh}
.code{display:table;margin:0;font:.85rem/1.5 ui-monospace,monospace}.code td{white-space:pre;border-width:1px 0}
.code .at{color:#868da0;text-align:right;user-select:none}.code .by span{position:sticky;top:.25rem}
"""

CAPABILITY = """.details{margin:1rem 0;color:#4a5264}.details summary{cursor:pointer}
.serves{border-left:4px solid #4f74e8;padding-left:.8rem;color:#424a5c}h3.serves{margin-top:2.5rem;font-weight:normal}
.requirement h3,.requirement h4{font-size:1.05rem;margin-bottom:.3rem;color:#151a26}.requirement ul{margin-top:.3rem}
.id,.also{color:#4a5264;font-size:.85rem;font-weight:normal}.also{margin:.3rem 0}
.unbuilt{background:#fdecc8;color:#5c3c00;border-radius:99px;padding:1px 8px;font-size:12px;font-weight:600;
white-space:nowrap}
"""

FRONT = """.purpose{font-size:1.2rem;line-height:1.5}.jobs,.shown{list-style:none;padding:0}
.jobs li{margin:.6rem 0;padding:12px 16px;border-radius:8px;background:#f1f2f6}.jobs small{display:block;color:#4a5264}
.shown li{margin:.4rem 0}.count{color:#4a5264;margin-left:.5rem;font-size:13px}
.what{color:#424a5c;font-size:.95rem;line-height:1.4}.what>*{margin:0}.what>*+*{margin-top:.3rem}
.contents{display:flex;flex-wrap:wrap;gap:.2rem 1.2rem;margin:1rem 0;font-size:14px}.date{color:#4a5264;margin-left:.5rem}
"""

SEARCH = """.found{list-style:none;padding:0}.found li{margin:.4rem 0}h2{font-size:1.15rem}
"""

WORK = """.board{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;align-items:start}
.column{background:#f4f5f8;border-radius:12px;padding:12px 14px;min-width:0}
.column h2{font-size:1.05rem;margin:.3rem 0 .8rem}
.cards{list-style:none;padding:0;margin:0}.cards .card{padding:10px 12px;margin:0 0 8px;border-radius:8px}
.cards .title{display:block;color:#151a26}.cards small{display:block;color:#4a5264;margin-top:4px}
@media (max-width:900px){.board{grid-template-columns:1fr}}
"""

CSS = LAYOUT + TEXT + CODE + CAPABILITY + FRONT + SEARCH + WORK
