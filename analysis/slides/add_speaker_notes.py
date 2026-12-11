import sys
from pptx import Presentation
SRC, OUT, MD = sys.argv[1:4]
S = {
1: ('0:10', '主席、各位先進大家好，我是台北榮總胸腔部張芝榕，今天代表 NTMPD-TAIWAN 研究團隊報告。'),
2: ('0:15', '今天報告的是 NTM 肺病痰培養陰轉的動態，依菌種與處置方式比較。這是六家醫院參與的前瞻性多中心研究的期中分析。'),
3: ('0:40', '在東亞，NTM 肺病上升、結核下降：日本 2014 年肺 NTM 病年發生率每 10 萬人 14.7，已超過培養陽性肺結核；韓國 NTM 病人數約在 2020 年追上結核。夏威夷在同一地區比較不同族群，也發現日裔、華裔、越裔、韓裔的盛行率約為白人的兩倍。'
          '台灣同樣上升，全國健保資料 2012 到 2019 年年發生率從每 10 萬人 5.4 升到 8.9，主要菌種是 MAC 與 MABC，南部 MABC 比例與 MAC 相當。'),
4: ('0:50', '診斷後要觀察還是治療？2020 年指引條件式建議符合診斷者啟動治療，尤其抹片陽性或空洞，但也承認部分病人可以先觀察。空洞或嚴重 MAC 初始期建議加 IV amikacin 至少 2 到 3 個月；MABC 初始期至少三種有效藥物；MAC 療程持續到陰轉後至少 12 個月。台灣全國資料中，只有約四分之一病人接受多藥治療。'
          '為什麼要看痰培養陰轉？文獻顯示，陰轉或微生物學治癒與死亡風險降低約一半相關；MAC 三藥治療一年以上持續陰轉約 65%，MABC 則明顯受亞型影響，massiliense 88%、abscessus 只有 25%。'),
5: ('0:35', '未治療病人的 spontaneous conversion，主要來自韓國單中心長期資料：NC-NB 型 MAC 中位 5 年約 52%，MABC 平均 3.7 年只有 26%，且陰轉後約四分之一會復發。'
          '目前的缺口是：前 3 到 6 個月的早期動態少有報告、同一世代內比較觀察與治療、MAC 與 MABC 的前瞻性資料有限，以及 IV amikacin 停藥後的早期變化缺乏本土資料。'),
6: ('0:15', '因此我們的目的是：描述前 6 個月的痰培養陰轉動態；依菌種與處置方式比較；並在治療的 MAC 中比較有無使用 IV amikacin。'),
7: ('0:25', '這是 2024 年開始收案的前瞻性多中心世代研究，目前 6 家醫院、237 位病人，收案條件為符合 2020 年指引的 NTM 肺病診斷，觀察組與治療組都可收案。主要分析收案時痰培養陽性者，第 3 和第 6 個月痰培養陰性的比例。'),
8: ('0:15', '治療組在收案、3、6、12、18、24 個月追蹤，觀察組沒有第 3 個月；觀察中改為治療者，重新以治療組追蹤兩年。'),
9: ('0:30', '病人中位年齡 69 歲、女性約七成，多數不吸菸，三分之二有支氣管擴張。治療組抹片陽性明顯較多，60% 比 35%，BMI 和 FEV1 也較低，顯示醫師傾向治療較嚴重的病人。'),
10: ('0:20', '共病方面，觀察組 GERD 較多，治療組陳舊性肺結核偏多；其他共病、合併感染和 A. fumigatus IgG 兩組相近。'),
11: ('0:20', '兩組菌種組成相近，MAC 約一半、MABC 約三分之一。可評估陰轉的病人，觀察組 54 人、治療組 62 人。'),
12: ('0:35', '治療組 CXR 分數較高、空洞較多，觀察組以非空洞 NB 型為主。右邊先看治療組：CXR 越嚴重，6 個月陰轉越低，Brixia 0 到 3 分 88%、4 到 6 分 63%、7 分以上 41%，趨勢 p 等於 0.019；A. fumigatus IgG 高低則沒有差異，58% 對 59%。'),
13: ('0:20', '加入觀察組後，觀察組各層陰轉約 20 到 40%，沒有梯度；但每一層治療組都高於觀察組。'),
15: ('0:30', '處方方面，MAC 有 89% 使用三種以上藥物，四分之一合併 IV amikacin。MABC 初始期八成用 IV amikacin、近六成用 tigecycline，但只有一半用滿三種藥，低於指引建議的至少三種有效藥物；持續期以 linezolid 和吸入型 amikacin 為主。'),
16: ('0:30', '症狀方面，治療組 6 個月有 66% 改善，觀察組 50%；症狀分數下降中位數 2.5 對 0.5 分，p 等於 0.002。治療組內，6 個月陰轉者 72% 改善、仍陽性者 50%，但分數變化沒有統計差異。'),
17: ('0:55', '這是主要結果。實線是治療組：沒有用 IV amikacin 的 MAC，第 3 和第 6 個月分別是 52% 和 57%，MABC 是 50% 和 57%，兩菌種相近。合併 IV amikacin 的 MAC 第 3 個月 60%，第 6 個月只剩 20%；這組病人空洞比例 64%、病況較重，而且只有 5 人，但提示 IV amikacin 停藥後，早期陰轉不一定能維持。'
           '虛線是觀察組，6 個月 spontaneous conversion，MAC 35%、MABC 只有 12%。整體來看，治療組 6 個月陰轉 53%，觀察組 22%。'),
18: ('0:35', '觀察組有 8.8% 在追蹤中轉為治療，中位時間 2.2 個月。和持續觀察者相比，轉治療者收案時痰培養陽性套數較多，3 套比 2 套，空洞也較多，55% 比 21%；年齡、菌種和症狀則相近。分析依收案時組別進行；排除這 11 人後，觀察組陰轉 MAC 33%、MABC 13%，結論不變。'),
19: ('0:30', '研究限制包括：可評估 6 個月陰轉的人數仍少；痰培養只記錄單一時間點，陰轉並非連續三套陰性；多數醫院沒有 MABC 亞型與藥敏資料；以及處方紀錄不完整、多重比較未校正。'),
20: ('0:35', '總結：觀察下 MAC spontaneous conversion 多於 MABC；治療下兩菌種 6 個月陰轉相近，症狀改善也較多；MAC 合併 IV amikacin 的早期陰轉沒有維持，需要有效的 consolidation regimen；CXR 越嚴重陰轉越低，IgG 則無關。樣本數仍小，需要更多個案與更長追蹤確認。'),
21: ('0:10', '感謝各參與醫院的醫師、研究助理與病人，以及學會的支持。謝謝大家，敬請指教。'),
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
md.insert(2, f'念稿約 {tot//60} 分 {tot%60} 秒（以每分鐘 250 字估算），加上換頁與停頓約 10 分鐘。第 14 張為隱藏頁，未列入。'); md.insert(3, '')
open(MD, 'w').write('\n'.join(md))
print(tot // 60, tot % 60, sum(len(v[1]) for v in S.values()))
