import sys
from pptx import Presentation
SRC, OUT = sys.argv[1:3]
p = Presentation(SRC)
s = p.slides[3]
NEW = {'療程：持續至痰培養陰轉後至少': 'MAC 療程：陰轉後至少 12 個月；MABC 療程未定（多數研究 >12 個月），建議專家諮詢',
       '陰轉或微生物學治癒與較低死亡率相關：韓國': '陰轉或微生物學治癒者死亡風險較低（觀察性研究）：韓國 Kim 2023（n=382）aHR 0.52、Im 2022（n=712）aHR 0.51'}
n = 0
for sh in s.shapes:
    if not sh.has_text_frame: continue
    for pp in sh.text_frame.paragraphs:
        rs = pp.runs
        if rs and rs[0].text in NEW:
            rs[0].text = NEW[rs[0].text]; n += 1
            for r in rs[1:]: r.text = ''
p.save(OUT); print('fixed', n)
