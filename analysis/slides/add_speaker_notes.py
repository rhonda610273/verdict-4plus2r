import sys
from pptx import Presentation
SRC, OUT, MD = sys.argv[1:4]
S = {
1: ('0:10', '主席、各位先進大家好，我是台北榮總胸腔部張芝榕，今天代表 NTMPD-TAIWAN 研究團隊報告。'),
2: ('0:20', '今天的題目是「非結核分枝桿菌肺病痰培養陰轉的動態：依菌種與處置方式的比較」。這是六家醫院共同參與的前瞻性多中心世代研究，今天報告的是期中分析的結果。'),
3: ('0:50', '先看背景。在東亞，NTM 肺病正在上升、結核在下降。日本 2014 年肺 NTM 病的發生率已達每 10 萬人 14.7，超過培養陽性的肺結核；韓國 NTM 病人數從 2010 年起持續上升，大約在 2020 年與結核相當，以中老年女性為主。夏威夷的研究在同一個地區比較不同族群，發現日裔、華裔、越裔、韓裔的 NTM 肺病盛行率約是白人的兩倍。'
          '台灣也是同樣的趨勢：全國健保資料顯示，2012 到 2019 年 NTM 肺病發生率從每 10 萬人年 5.4 上升到 8.9。台灣最主要的兩大菌種是 MAC 與 MABC，而且有南北差異，南部 MABC 的比例和 MAC 相當。'),
4: ('1:00', '那麼診斷之後，要觀察還是治療？2020 年 ATS/ERS/ESCMID/IDSA 指引對符合診斷的病人是「條件式」建議啟動治療，尤其是抹片陽性或有空洞的病人；但指引也說明，部分病人 watchful waiting 是合理的選擇。'
          '治療上，空洞型、嚴重支氣管擴張型或 macrolide 抗藥的 MAC，初始期建議加入 IV amikacin 至少 2 到 3 個月；MABC 初始期至少要三種有效藥物；MAC 的療程要持續到痰培養陰轉後至少 12 個月。在台灣的真實世界，全國健保資料中只有約四分之一的 NTM 肺病病人接受多藥治療，多數是先觀察。'
          '為什麼看痰培養陰轉？右邊整理的文獻顯示，陰轉或微生物學治癒與死亡風險降低約一半相關；MAC 接受三藥治療一年以上，持續陰轉約 65%；MABC 則受亞型影響很大，massiliense 陰轉 88%，abscessus 只有 25%。所以痰培養陰轉是評估病程和治療反應的關鍵指標。'),
5: ('0:45', '那不治療的病人會不會自己陰轉？目前的資料主要來自韓國 Asan 單中心。Kim 2021 年的研究中，未治療的 NC-NB 型 MAC 中位追蹤 5 年，有 52% spontaneous conversion；Jo 2020 年的研究中，兩年以上未治療的 MABC 平均追蹤 3.7 年，只有 26%。而且陰轉之後，大約四分之一會在一年半到兩年後再陽轉。'
          '這些研究都是長期累積的數字，留下三個缺口：第一，前 3 到 6 個月的早期痰培養動態很少被報告；第二，在同一個世代裡同時比較觀察與治療、MAC 與 MABC 的前瞻性資料有限；第三，MAC 合併 IV amikacin、停藥後的早期細菌學變化，台灣仍缺乏多中心前瞻性的資料。'),
6: ('0:20', '因此我們的研究目的有三個：第一，描述 NTM 肺病前 6 個月的痰培養陰轉動態；第二，依菌種 MAC 與 MABC、以及處置方式觀察與治療進行比較；第三，在接受治療的 MAC 病人中，比較有沒有使用 IV amikacin。'),
7: ('0:30', '研究方法方面，這是 NTMPD-TAIWAN 前瞻性多中心世代研究，2024 年開始收案，目前有 6 家醫院、237 位病人。收案條件是符合 2020 年指引的 NTM 肺病診斷，微生物學依據包括痰液培養兩套以上陽性、BAL 或 wash 一套陽性，或肺切片典型變化加上培養陽性；觀察組與治療組都可以收案。主要分析對象是收案時痰培養陽性的病人，計算第 3 和第 6 個月痰培養陰性的比例。'),
8: ('0:25', '追蹤時程上，治療組在收案、3、6、12、18、24 個月追蹤，觀察組沒有第 3 個月的訪視。每次追蹤收集症狀量表、痰液抹片與培養、胸部 X 光、血液檢查與治療紀錄；CT 和肺功能在收案、12 和 24 個月。觀察組如果在追蹤中改為治療，會重新以治療組追蹤兩年。'),
9: ('0:40', '接下來是結果。病人的中位年齡 69 歲，女性約七成，絕大多數不吸菸，三分之二有支氣管擴張。和觀察組比較，治療組的抹片陽性比例明顯較高，60% 比 35%；BMI 和 FEV1 也較低。也就是說，醫師傾向治療病況比較嚴重、菌量比較高的病人。'),
10: ('0:30', '共病方面，觀察組 GERD 較多，31% 比 12%，過去 NTM 病史也偏多；治療組陳舊性肺結核比較多，但後兩者都只是接近顯著。糖尿病、惡性腫瘤、COPD 兩組相近。合併感染約 8%，A. fumigatus IgG 大於等於 40 的比例約三成，兩組也相近。'),
11: ('0:25', '菌種方面，兩組組成相近，MAC 約一半，MABC 約三分之一。收案時痰培養陽性、且有第 3 或第 6 個月培養可以評估陰轉的病人，觀察組 54 人、治療組 62 人。'),
12: ('0:40', '影像方面，治療組 CXR Brixia 分數較高、CT 空洞也較多，38% 比 25%；觀察組則以非空洞的結節支氣管擴張型為主。右邊先看治療組：CXR 越嚴重，6 個月陰轉率越低，Brixia 0 到 3 分是 88%，4 到 6 分 63%，7 分以上只有 41%，趨勢檢定 p 等於 0.019。另外，A. fumigatus IgG 高低和陰轉沒有關係，58% 對 59%。'),
13: ('0:25', '接著加入觀察組。觀察組的 spontaneous conversion 本來就比較低，各層大約 20 到 40%，沒有明顯的梯度；而在每一層 CXR 嚴重度，治療組的陰轉率都高於觀察組。IgG 在觀察組同樣和陰轉無關。'),
15: ('0:40', '治療處方方面，MAC 有 89% 使用三種以上藥物，以 macrolide、ethambutol 和 rifamycin 為主，四分之一合併 IV amikacin。MABC 初始期 82% 使用 IV amikacin、57% 使用 tigecycline，但只有一半用滿三種藥，低於指引建議的至少三種有效藥物；持續期則以 linezolid 和吸入型 amikacin 為主。'),
16: ('0:35', '在症狀方面，我們用 RSS 症狀量表追蹤。治療組 6 個月有 66% 症狀改善，觀察組 50%；症狀分數下降的中位數，治療組 2.5 分、觀察組 0.5 分，p 等於 0.002。治療組中，6 個月陰轉的病人有 72% 改善，仍陽性的病人 50% 改善，但分數變化沒有統計差異。'),
17: ('1:00', '這是今天的主要結果，6 個月的痰培養陰轉。實線是治療組：沒有用 IV amikacin 的 MAC，第 3 個月 52%、第 6 個月 57%；MABC 是 50% 到 57%，兩個菌種在治療下相近。值得注意的是合併 IV amikacin 的 MAC，第 3 個月陰轉 60%，但第 6 個月只剩 20%。這組病人空洞比例 64%，病況較重，而且只有 5 位，但提示 IV amikacin 停藥後，早期陰轉不一定能維持。'
           '虛線是觀察組：6 個月 spontaneous conversion，MAC 35%、MABC 只有 12%。整體來看，治療組 6 個月陰轉 53%，觀察組 22%。'),
18: ('0:45', '觀察組中有 11 位、8.8% 在追蹤期間轉為治療，從收案到轉治療的中位時間是 2.2 個月。和持續觀察的病人相比，轉治療者收案時痰培養陽性套數較多，3 套比 2 套，CT 空洞也較多，55% 比 21%；年齡、菌種、CXR 分數和症狀則沒有明顯差異。我們的分析依收案時的組別進行，轉治療者算在觀察組；排除這 11 人後，觀察組的 spontaneous conversion，MAC 33%、MABC 13%，結論不變。'),
19: ('0:40', '本研究有幾項限制。第一，雖然收案時各組都超過百人，但能評估 6 個月陰轉的人數明顯較少，次族群多為個位數。第二，痰培養只記錄各時間點的結果，沒有記錄累積套數或「無痰」，陰轉也不是指引定義的連續三套陰性。第三，多數醫院沒有鑑定 MABC 亞型，也沒有藥敏資料。第四，處方選項沒有包含 clofazimine，MABC 初始期未達三藥的原因也沒有記錄。最後，混合感染沒有納入陰轉分析，CPA 和 ABPA 沒有正式評估，多重比較也沒有校正。'),
20: ('0:40', '總結：第一，觀察下 MAC 的 spontaneous conversion 多於 MABC，35% 比 12%。第二，治療下兩個菌種 6 個月陰轉相近，約 57%，而且症狀改善較多。第三，MAC 合併 IV amikacin 的早期陰轉沒有維持，需要有效的 consolidation regimen。第四，CXR 越嚴重陰轉越低，而 Aspergillus IgG 高低和陰轉無關。最後，目前樣本數仍小，需要更多個案與更長的追蹤來確認。'),
21: ('0:10', '感謝 NTMPD-TAIWAN 各參與醫院的醫師、研究助理與病人，也感謝學會的支持。謝謝大家，敬請指教。'),
}
prs = Presentation(SRC)
md = ['# NTMPD-TAIWAN TSPCCM 2026 口頭報告講稿', '']
tot = 0
for i, s in enumerate(prs.slides, 1):
    if i not in S:
        continue
    t, txt = S[i]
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
md.insert(2, f'總長約 {tot//60} 分 {tot%60} 秒（第 14 張為隱藏頁，未列入）。'); md.insert(3, '')
open(MD, 'w').write('\n'.join(md))
print(tot // 60, tot % 60, sum(len(v[1]) for v in S.values()))
