import sys
from pptx import Presentation
SRC, OUT, MD = sys.argv[1:4]
S = {
1: ('', '主席、各位先進大家好，我是台北榮總胸腔部張芝榕，代表 NTMPD-TAIWAN 研究團隊報告。'),
2: ('', '今天報告六家醫院前瞻性多中心研究的期中分析：NTM 肺病依菌種與處置方式的痰培養陰轉動態。'),
3: ('', '東亞 NTM 肺病上升、結核下降：日本、韓國的 NTM 病已追上或超過結核，東亞裔盛行率約為白人的兩倍。台灣全國發生率在 2012 到 2019 年從每 10 萬人年 5.4 升到 8.9，以 MAC 與 MABC 為主。'),
4: ('', '指引條件式建議符合診斷者治療，但也接受部分病人先觀察；嚴重 MAC 初始期加 IV amikacin 至少 2 到 3 個月，MAC 療程到陰轉後至少 12 個月。台灣只有約四分之一病人接受多藥治療。陰轉的病人，校正後死亡風險約為未陰轉者的一半，所以陰轉是重要指標。'),
5: ('', '未治療的 spontaneous conversion 多來自韓國長期資料：MAC 約 52%、MABC 26%。前 6 個月的早期動態，以及觀察與治療、MAC 與 MABC 的同世代比較，仍缺乏本土前瞻性資料。'),
6: ('', '因此我們描述前 6 個月的陰轉動態，依菌種與處置比較，並在治療的 MAC 中比較有無 IV amikacin。'),
7: ('', '本研究 2024 年起收案，6 家醫院、237 位病人，觀察組與治療組都可收案，分析收案時痰培養陽性者第 3 和第 6 個月的陰轉比例。'),
8: ('', '治療組在第 3 個月多一次追蹤，觀察中改為治療者，重新以治療組追蹤。'),
9: ('', '治療組抹片陽性較多，60% 比 35%，BMI 和 FEV1 也較低，顯示醫師傾向治療病況較重、菌量較高的病人。'),
10: ('', '共病大致相近，觀察組 GERD 較多。'),
11: ('', '兩組菌種都是 MAC 約一半、MABC 約三分之一。'),
12: ('', '治療組空洞較多。在治療組，CXR 越嚴重，6 個月陰轉越低，從 88% 降到 41%，趨勢 p 等於 0.019；A. fumigatus IgG 高低則沒有差異。'),
13: ('', '加入觀察組，觀察組各層都只有 20 到 40%，沒有梯度，而且每一層都低於治療組。'),
15: ('', '處方方面，MAC 近九成用三藥；MABC 初始期八成用 IV amikacin，但只有一半用滿三種藥，低於指引建議。'),
16: ('', '症狀上，治療組 66% 改善，觀察組 50%，症狀分數下降 2.5 比 0.5 分，p 等於 0.002。'),
17: ('', '主要結果：治療下，MAC 和 MABC 的 6 個月陰轉都約 57%；合併 IV amikacin 的 MAC 第 3 個月 60%，第 6 個月只剩 20%，這組空洞比例 64%、只有 5 人，但提示 IV amikacin 停藥後，早期陰轉不一定能維持，需要有效的 consolidation regimen。觀察下，spontaneous conversion MAC 35%、MABC 只有 12%。整體而言，治療組 53%、觀察組 22%。'),
18: ('', '觀察組有 8.8% 轉為治療，中位 2.2 個月，這些人收案時痰培養陽性套數較多、空洞也較多；分析依收案組別，排除他們後觀察組陰轉 MAC 33%、MABC 13%，結論不變。'),
19: ('', '限制包括人數仍少、陰轉只看單次培養，以及缺乏 MABC 亞型與藥敏資料。'),
20: ('', '總結：觀察下 MAC 自發陰轉多於 MABC；治療下兩菌種相近且症狀改善較多；MAC 合併 IV amikacin 的早期陰轉沒有維持；CXR 越嚴重陰轉越低。仍需更多個案與更長追蹤確認。'),
21: ('', '感謝各參與醫院與學會的支持，謝謝大家，敬請指教。'),
}
prs = Presentation(SRC)
md = ['# NTMPD-TAIWAN TSPCCM 2026 口頭報告講稿', '']
tot = 0
for i, s in enumerate(prs.slides, 1):
    if i not in S:
        continue
    _, txt = S[i]
    import re as _re
    w = len(_re.sub(r'[A-Za-z]', '', txt)) + 0.5 * len(_re.findall(r'[A-Za-z]', txt))
    secs = max(10, int(round(w / 250 * 60 / 5) * 5)); t = f'{secs//60}:{secs%60:02d}'
    m, sec = map(int, t.split(':')); tot += m * 60 + sec
    old = (s.notes_slide.notes_text_frame.text.strip() if s.notes_slide.notes_text_frame is not None else '') if s.has_notes_slide else ''
    note = f'【講稿｜約 {t}】\n{txt}'
    if old and len(old) > 30:
        note += f'\n\n【補充資料（被問到時）】\n{old}'
    ns = s.notes_slide
    if ns.notes_text_frame is None:
        import copy
        donor = next(x.notes_slide for x in prs.slides if x.has_notes_slide and x.notes_slide.notes_text_frame is not None)
        ns.shapes._spTree.append(copy.deepcopy(donor.notes_placeholder._element))
    ns.notes_text_frame.text = note
    title = next((sh.text_frame.text.split('\n')[0] for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip() and not sh.text_frame.text.startswith('NTMPD-TAIWAN｜')), '')
    md += [f'## 第 {i} 張｜{title}（約 {t}）', '', txt, '']
prs.save(OUT)
md.insert(2, f'念稿約 {tot//60} 分 {tot%60} 秒（以每分鐘 250 字估算），加上換頁與停頓約 7 分鐘。第 14 張為隱藏頁，未列入。'); md.insert(3, '')
open(MD, 'w').write('\n'.join(md))
print(tot // 60, tot % 60, sum(len(v[1]) for v in S.values()))
