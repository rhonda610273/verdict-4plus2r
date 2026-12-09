import copy, re, sys
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from lxml import etree

SRC, OUT = sys.argv[1], sys.argv[2]
P = lambda v: Emu(int(v * 6350))          # 1920-px canvas -> EMU
DK, MU, OR, BL, WH = '14213D', '4A5568', 'C8641E', '2E6DA4', 'FFFFFF'
prs = Presentation(SRC)
tpl = prs.slides[2]                      # current Background slide

def find(slide, name):
    return next(sh for sh in slide.shapes if sh.name == name)

def new_slide(title, after_idx):
    s = prs.slides.add_slide(tpl.slide_layout)
    for ph in list(s.placeholders):
        ph._element.getparent().remove(ph._element)
    # background picture: copy element + relationship
    pic = find(tpl, 'Image 0')
    el = copy.deepcopy(pic._element)
    rid = s.part.relate_to(tpl.part.related_part(pic._element.blip_rId), 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image')
    el.xpath('.//a:blip')[0].set('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed', rid)
    s.shapes._spTree.append(el)
    for nm in ('Text 0', 'Text 17'):
        e = copy.deepcopy(find(tpl, nm)._element)
        s.shapes._spTree.append(e)
    t = [sh for sh in s.shapes if sh.name == 'Text 0'][0]
    _set_text(t, title)
    # move into position
    lst = prs.slides._sldIdLst
    ids = list(lst)
    lst.remove(ids[-1]); lst.insert(after_idx + 1, ids[-1])
    return s

def _set_text(shape, text):
    p = shape.text_frame.paragraphs[0]
    runs = p.runs
    runs[0].text = text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)

def font(run, sz, color=DK, bold=False):
    run.font.size = Pt(sz); run.font.bold = bold; run.font.name = 'Arial'
    run.font.color.rgb = RGBColor.from_string(color)
    rPr = run._r.get_or_add_rPr()
    for tag in ('ea', 'cs'):
        el = rPr.find('{http://schemas.openxmlformats.org/drawingml/2006/main}' + tag)
        if el is None:
            el = etree.SubElement(rPr, '{http://schemas.openxmlformats.org/drawingml/2006/main}' + tag)
        el.set('typeface', 'Arial')

def card(s, x, y, w, h, top=None):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, P(x), P(y), P(w), P(h))
    sh.adjustments[0] = min(0.5, 16 / min(w, h))
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(WH)
    sf = sh.fill._xPr.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}srgbClr')
    a = etree.SubElement(sf, '{http://schemas.openxmlformats.org/drawingml/2006/main}alpha'); a.set('val', '80000')
    sh.line.fill.background(); sh.shadow.inherit = False
    if top:
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, P(x + 8), P(y), P(w - 16), P(6))
        b.fill.solid(); b.fill.fore_color.rgb = RGBColor.from_string(top); b.line.fill.background(); b.shadow.inherit = False
    return sh

def text(s, x, y, w, h, paras, sz=15, color=DK, bullet=False, spacing=1.4, align=None, anchor=None):
    """paras: list of str or list of (text,bold,color) runs."""
    tb = s.shapes.add_textbox(P(x), P(y), P(w), P(h)); tf = tb.text_frame; tf.word_wrap = True
    for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'):
        setattr(tf, m, 0)
    if anchor: tf.vertical_anchor = anchor
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = spacing
        if align: p.alignment = align
        if i: p.space_before = Pt(sz * 0.45)
        runs = [(para, False, color)] if isinstance(para, str) else para
        for t, b, c in runs:
            r = p.add_run(); r.text = t; font(r, sz, c or color, b)
        if bullet:
            pPr = p._p.get_or_add_pPr(); pPr.set('marL', str(int(P(30)))); pPr.set('indent', str(-int(P(30))))
            bu = etree.SubElement(pPr, '{http://schemas.openxmlformats.org/drawingml/2006/main}buChar'); bu.set('char', '•')
    return tb

def ref(s, t):
    text(s, 128, 900, 1664, 30, [t], sz=11, color=MU, spacing=1.2)

def kpi(s, x, y, w, h, big, cap, col):
    card(s, x, y, w, h, top=col)
    text(s, x + 30, y + 30, w - 60, 80, [big], sz=30, color=col, spacing=1.0)
    for r in s.shapes[-1].text_frame.paragraphs[0].runs: r.font.bold = True
    text(s, x + 30, y + 130, w - 60, h - 140, cap.split('\n'), sz=14, color=DK, spacing=1.3)

# ---------- B0 East Asia trend (image placeholders)
b0 = new_slide('Background（一）：東亞 NTM 上升、TB 下降', 2)
text(b0, 128, 215, 1664, 40, ['日本、韓國 NTM 病已追上或超過結核；亞裔族群 NTM 肺病盛行率較高'], sz=15, color=MU)
def slot(x, title, cap):
    ph = b0.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, P(x), P(280), P(528), P(400))
    ph.adjustments[0] = 0.04; ph.fill.background(); ph.shadow.inherit = False
    ph.line.color.rgb = RGBColor.from_string('9AA5B1'); ph.line.width = Pt(1.5); ph.line.dash_style = 4
    r = ph.text_frame.paragraphs[0].add_run(); r.text = '圖片位置'; font(r, 14, '9AA5B1'); ph.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    text(b0, x, 700, 528, 40, [title], sz=16, color=OR)
    for rr in b0.shapes[-1].text_frame.paragraphs[0].runs: rr.font.bold = True
    text(b0, x, 748, 528, 140, cap, sz=13, spacing=1.3)
slot(128, '日本', ['肺 NTM 病發生率 14.7／10 萬（2014）', '已超過培養陽性肺結核（約 10／10 萬）'])
slot(696, '韓國', ['NTM 病人數 2010 年起持續上升，約 2020 年與 TB 相當', '以 50–70 歲女性為主'])
slot(1264, '夏威夷（族群差異）', ['日裔、華裔、越裔、韓裔 NTM 肺病盛行率', '約為白人的 2 倍'])
ref(b0, 'Namkoong H, et al. Emerg Infect Dis 2016;22:1116–7｜Kim JY, et al. Open Forum Infect Dis 2022;9:ofac649｜Adjemian J, et al. Emerg Infect Dis 2017;23:439–47')

# ---------- B1 epidemiology (left: key numbers, right: space for the user's figures)
b1 = new_slide('Background（二）：台灣 NTM-PD 疾病負擔上升', 3)
text(b1, 128, 215, 1664, 40, ['MAC 與 MABC 為台灣 NTM 肺病最主要的兩大菌種，且有南北差異'], sz=15, color=MU)
def row(y, big, cap, col):
    card(b1, 128, y, 620, 180, top=col)
    text(b1, 158, y + 26, 560, 70, [big], sz=26, color=col, spacing=1.0)
    for r in b1.shapes[-1].text_frame.paragraphs[0].runs: r.font.bold = True
    text(b1, 158, y + 96, 560, 80, cap.split('\n'), sz=13, spacing=1.25)
row(270, '5.4 → 8.9', '全國 NTM-LD 發生率（每 10 萬人年）\n2012→2019；治療者 1.3→2.2', BL)
row(470, '46.0', '每 10 萬人年（hospital-based）\n兩大醫學中心體系，2010–2014', BL)
row(670, '南北菌種不同', '北部 MAC 42.3%、MABC 20.7%\n南部 MAC 27.3%、MABC 27.7%', OR)
ph = b1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, P(788), P(270), P(1004), P(580))
ph.adjustments[0] = 0.03; ph.fill.background(); ph.shadow.inherit = False
ph.line.color.rgb = RGBColor.from_string('9AA5B1'); ph.line.width = Pt(1.5); ph.line.dash_style = 4
tf = ph.text_frame; tf.paragraphs[0].alignment = PP_ALIGN.CENTER
r = tf.paragraphs[0].add_run(); r.text = '圖片位置（放入後刪除此框）'; font(r, 16, '9AA5B1')
ref(b1, 'Lee MR, et al. J Formos Med Assoc 2020;119(Suppl 1):S4–S12｜Chang CH, et al. J Glob Health 2026;16:04292')

# ---------- B2 management
b2 = new_slide('Background（三）：觀察或治療？臨床處置分歧', 4)
card(b2, 128, 230, 812, 640, top=BL)
text(b2, 164, 262, 740, 40, ['2020 ATS/ERS/ESCMID/IDSA 指引'], sz=17, color=BL)
for r in b2.shapes[-1].text_frame.paragraphs[0].runs: r.font.bold = True
text(b2, 164, 322, 740, 450, ['符合診斷者建議啟動治療，而非 watchful waiting，尤其是抹片陽性或空洞',
     '但「符合診斷不代表一定需要抗生素」：應依菌種、病人意願與治療目標個別化決定',
     '空洞、嚴重 NB 型或 macrolide 抗藥 MAC：初始期建議加入 parenteral amikacin（或 streptomycin），至少 2–3 個月',
     'MABC：初始期至少 3 種有效藥物，含靜脈用藥',
     '療程：持續至痰培養陰轉後至少 12 個月'], sz=15, bullet=True)
card(b2, 980, 230, 812, 640, top=OR)
text(b2, 1016, 262, 740, 40, ['台灣真實世界：多數先觀察'], sz=17, color=OR)
for r in b2.shapes[-1].text_frame.paragraphs[0].runs: r.font.bold = True
text(b2, 1016, 305, 740, 110, ['22.8%'], sz=48, color=OR, spacing=1.0)
for r in b2.shapes[-1].text_frame.paragraphs[0].runs: r.font.bold = True
text(b2, 1016, 420, 740, 80, ['確診 NTM-LD 後一年內啟動抗 NTM 治療（18/79）'], sz=16)
text(b2, 1016, 520, 740, 330, ['台灣 16 家醫院支氣管擴張症世代（n=2,717），其中 79 人確診 NTM-LD',
     '菌種：MABC 43%、MAC 38%、M. kansasii 13%',
     '超過七成採觀察追蹤',
     '全國健保資料：≥28 天多藥治療僅 24%，指引三藥僅 18%'], sz=14, bullet=True, color=DK)
ref(b2, 'Daley CL, et al. Eur Respir J 2020;56:2000535｜Wang PH, et al. Open Forum Infect Dis 2024;11(8):ofae427｜Chang CH, et al. J Glob Health 2026;16:04292')

# ---------- B3 why conversion matters
b3 = new_slide('Background（四）：痰培養陰轉的臨床意義', 5)
card(b3, 128, 230, 812, 600, top=OR)
text(b3, 164, 262, 740, 40, ['台灣多中心 MAC-LD 世代（n=126）'], sz=17, color=OR)
for r in b3.shapes[-1].text_frame.paragraphs[0].runs: r.font.bold = True
text(b3, 164, 320, 360, 110, ['60%'], sz=48, color=OR, spacing=1.0)
for r in b3.shapes[-1].text_frame.paragraphs[0].runs: r.font.bold = True
text(b3, 164, 450, 360, 80, ['痰培養持續陽性 >1 年'], sz=15)
text(b3, 560, 320, 360, 110, ['54%'], sz=48, color=OR, spacing=1.0)
for r in b3.shapes[-1].text_frame.paragraphs[0].runs: r.font.bold = True
text(b3, 560, 450, 360, 80, ['持續陽性者影像惡化（OR 3.3）'], sz=15)
text(b3, 164, 580, 740, 230, ['持續陽性的預測因子：BMI 低、NB 型、抹片價數上升',
     '持續陽性與影像惡化相關 → 追蹤痰培養是否陰轉是評估病程的關鍵'], sz=15, bullet=True)
card(b3, 980, 230, 812, 600, top=BL)
text(b3, 1016, 262, 740, 40, ['陰轉與預後（Winthrop 2025 review）'], sz=17, color=BL)
for r in b3.shapes[-1].text_frame.paragraphs[0].runs: r.font.bold = True
text(b3, 1016, 330, 740, 480, ['陰轉或微生物學治癒與較低死亡率相關：韓國 Kim 2023（n=382）aHR 0.52；Im 2022（n=712）aHR 0.51',
     'MAC 指引三藥治療 ≥1 年，持續陰轉約 65%；治療 ≥6 個月仍未陰轉稱 refractory',
     'MABC 受亞型影響：massiliense 陰轉 88% vs abscessus 25%',
     '各研究陰轉定義不一，與症狀、肺功能的關聯仍缺高品質證據'], sz=15, bullet=True)
ref(b3, 'Pan SW, et al. Clin Infect Dis 2017;65:927–34｜Winthrop KL, et al. Respir Med 2025;241:108052')

# ---------- B4 knowledge gap
b4 = new_slide('Background（五）：已知與未知', 6)
card(b4, 128, 230, 1664, 330)
text(b4, 164, 258, 1592, 40, ['未治療病人的 spontaneous conversion：多為韓國單中心、長期追蹤資料'], sz=16, color=DK)
for r in b4.shapes[-1].text_frame.paragraphs[0].runs: r.font.bold = True
rows = [('研究', '族群', '追蹤', 'spontaneous conversion', '陰轉後復發'),
        ('Kim 2021（Asan）', 'NC-NB MAC，未治療', '中位數 5 年', '52%（106/203）', '24%，中位數 25 個月'),
        ('Jo 2020（Asan）', 'MABC，≥2 年未治療', '平均 3.7 年', '26%（24/93）', '28%，中位數 18 個月')]
tbl = b4.shapes.add_table(3, 5, P(164), P(318), P(1592), P(210)).table
widths = [300, 330, 230, 380, 352]
for j, wv in enumerate(widths): tbl.columns[j].width = P(wv)
for i, row in enumerate(rows):
    for j, v in enumerate(row):
        c = tbl.cell(i, j); c.text = ''
        c.fill.solid(); c.fill.fore_color.rgb = RGBColor.from_string(DK if i == 0 else ('FFFFFF' if i % 2 else 'F1F3F6'))
        r = c.text_frame.paragraphs[0].add_run(); r.text = v; font(r, 14, WH if i == 0 else DK, i == 0)
        c.margin_left = c.margin_right = P(14); c.margin_top = c.margin_bottom = P(8)
card(b4, 128, 590, 1664, 280, top=OR)
text(b4, 164, 620, 1592, 40, ['Knowledge gap'], sz=17, color=OR)
for r in b4.shapes[-1].text_frame.paragraphs[0].runs: r.font.bold = True
text(b4, 164, 672, 1592, 190, ['前 3–6 個月的早期痰培養動態少有報告',
     '同一世代內比較觀察 vs 治療、MAC vs MABC 的前瞻性資料有限',
     'MAC 併用 IV amikacin 停用後的早期細菌學變化，缺乏台灣多中心前瞻性實證'], sz=15, bullet=True)
ref(b4, 'Kim OH, et al. J Infect Chemother 2021;27:1156–61｜Jo KW, et al. PLoS ONE 2020;15:e0232161')

# ---------- original slide 3 -> 研究目的 only
s3 = prs.slides[2]
for nm in ('Shape 1', 'Text 2', 'Text 3', 'Text 4'):
    e = find(s3, nm)._element; e.getparent().remove(e)
_set_text(find(s3, 'Text 0'), '研究目的')
dy = -1650000
for sh in s3.shapes:
    if sh.name in ('Image 0', 'Text 0', 'Text 17'): continue
    sh.top = sh.top + dy
    if sh.name.startswith('Text') and sh.name not in ('Text 0', 'Text 17', 'Text 7', 'Text 11', 'Text 15'):
        for p in sh.text_frame.paragraphs:
            for r in p.runs: r.font.size = Pt(20)
    if sh.name in ('Shape 5', 'Shape 9', 'Shape 13', 'Shape 6', 'Shape 10', 'Shape 14'):
        sh.height = sh.height + 900000
for nm in ('Text 8', 'Text 12', 'Text 16'):
    find(s3, nm).height = find(s3, nm).height + 800000

lst = prs.slides._sldIdLst; ids = list(lst); e3 = ids[2]; lst.remove(e3); lst.insert(7, e3)
# ---------- renumber footers (visible slides; repeated imaging slide keeps the same number)
n = 0; prev_title = None
for s in prs.slides:
    hidden = s._element.get('show') == '0'
    ft = [sh for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.startswith('NTMPD-TAIWAN｜')]
    tt = next((sh.text_frame.text for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), '')
    if not hidden and not (tt and tt == prev_title):
        n += 1
    prev_title = tt if not hidden else prev_title
    for f in ft:
        runs = [r for p in f.text_frame.paragraphs for r in p.runs]
        full = ''.join(r.text for r in runs)
        new = re.sub(r'｜\d+$', f'｜{n}', full)
        runs[0].text = new
        for r in runs[1:]: r.text = ''
for s in prs.slides:
    for sh in s.shapes:
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if '見第 9 張' in r.text: r.text = r.text.replace('見第 9 張', '見第 14 張')
prs.save(OUT)
print('saved', len(prs.slides))
