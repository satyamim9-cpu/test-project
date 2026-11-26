import os, subprocess, wave
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__)) + "/build"
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
BG = (14, 22, 40); PANEL = (26, 38, 64); FG = (236, 240, 248); MUTED = (150, 165, 190)
C = {"VALR": (86, 156, 255), "DM": (255, 179, 64), "QADI": (72, 205, 140), "GK": (180, 140, 255)}
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(s, b=False): return ImageFont.truetype(FB if b else F, s)

def base(title, sub=None, accent=(86, 156, 255)):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 10], fill=accent)
    d.text((100, 70), title, font=font(62, True), fill=FG)
    if sub: d.text((102, 155), sub, font=font(32), fill=MUTED)
    d.text((100, H - 60), "XAT Pattern & 5-Year Blueprint  |  2022 - 2026", font=font(22), fill=MUTED)
    return im, d

def bullets(d, items, x=110, y=250, size=38, gap=22, color=FG, dot=(86, 156, 255), width=1700):
    f = font(size)
    for it in items:
        words, lines, cur = it.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) > width - 60: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
        d.ellipse([x, y + size * 0.35, x + 16, y + size * 0.35 + 16], fill=dot)
        for ln in lines:
            d.text((x + 40, y), ln, font=f, fill=color); y += size + 12
        y += gap
    return y

def card(d, box, head, body, col, hs=40, bs=30):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, 22, fill=PANEL); d.rounded_rectangle([x0, y0, x0 + 12, y1], 6, fill=col)
    d.text((x0 + 40, y0 + 28), head, font=font(hs, True), fill=col)
    y = y0 + 28 + hs + 24
    for ln in body:
        d.text((x0 + 40, y), ln, font=font(bs), fill=FG); y += bs + 16

scenes = []
def scene(fn, narration): scenes.append((fn, narration))

# 1 Title
def s1():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for i, k in enumerate(["VALR", "DM", "QADI", "GK"]):
        d.rectangle([i * W // 4, 0, (i + 1) * W // 4, 14], fill=C[k])
    d.text((W // 2, 360), "XAT DECODED", font=font(120, True), fill=FG, anchor="mm")
    d.text((W // 2, 480), "Exam Pattern  +  5-Year Blueprint (2022 - 2026)", font=font(50), fill=MUTED, anchor="mm")
    labels = [("Verbal & Logical Reasoning", "VALR"), ("Decision Making", "DM"), ("Quant & Data Interpretation", "QADI")]
    for i, (t, k) in enumerate(labels):
        cx = 380 + i * 580
        d.rounded_rectangle([cx - 260, 620, cx + 260, 720], 50, outline=C[k], width=4)
        d.text((cx, 670), t, font=font(28, True), fill=C[k], anchor="mm")
    return im
scene(s1, "Welcome. In this video, we decode the X A T exam. First, the current pattern. Then, a blueprint of the last five years, from 2022 to 2026, across the three scoring sections: Verbal and Logical Reasoning, Decision Making, and Quantitative Ability with Data Interpretation.")

# 2 Pattern at a glance
def s2():
    im, d = base("The XAT Pattern at a Glance", "Computer-based test conducted by XLRI, held on the first Sunday of January")
    card(d, [100, 240, 1160, 900], "PART 1  -  decides your percentile", [
        "Verbal & Logical Reasoning ......... 26 Qs",
        "Decision Making ........................ 21 Qs",
        "Quant & Data Interpretation ....... 28 Qs",
        "", "Total: 75 questions  |  ~170 minutes",
        "No sectional time limit: you choose the order"], (86, 156, 255), bs=34)
    card(d, [1220, 240, 1820, 900], "PART 2  -  GK", [
        "General Knowledge", "20 Qs  |  ~10 minutes", "", "Not counted in the", "XAT percentile", "",
        "Used by some institutes", "at the final selection stage"], C["GK"], bs=32)
    return im
scene(s2, "Here is the pattern at a glance. Part one is what decides your percentile. It has seventy five questions: twenty six in Verbal and Logical Reasoning, twenty one in Decision Making, and twenty eight in Quant and Data Interpretation, in about one hundred and seventy minutes. There is no sectional time limit, so you choose the order. Part two is General Knowledge: twenty questions in about ten minutes. It is not counted in the percentile, but some institutes use it at the final selection stage.")

# 3 Marking
def s3():
    im, d = base("Marking Scheme", "The rules that shape your attempt strategy")
    boxes = [("+1", "Correct answer", C["QADI"]), ("-0.25", "Wrong answer", (255, 99, 99)),
             ("-0.10", "Each unanswered question\nbeyond the first 8 (Part 1)", C["DM"]), ("0", "No negatives\nin GK", C["GK"])]
    for i, (big, small, col) in enumerate(boxes):
        x = 100 + i * 435
        d.rounded_rectangle([x, 260, x + 400, 700], 26, fill=PANEL)
        d.text((x + 200, 410), big, font=font(120, True), fill=col, anchor="mm")
        d.multiline_text((x + 200, 590), small, font=font(32), fill=FG, anchor="mm", align="center", spacing=10)
    d.text((100, 780), "Takeaway: leaving many questions blank also costs marks, so aim for accurate, wide coverage.", font=font(34), fill=MUTED)
    d.text((100, 830), "Check the official XAT bulletin each year for the exact rule wording.", font=font(28), fill=MUTED)
    return im
scene(s3, "Now the marking scheme. Every correct answer gives plus one. Every wrong answer costs zero point two five. And there is a twist: in part one, after the first eight questions you leave unanswered, each additional unanswered question costs zero point one. General Knowledge has no negative marking. So leaving too many questions blank also hurts. Aim for accurate, wide coverage.")

# 4 Five-year table
DATA = {2022: (26, 21, 28, 25), 2023: (26, 22, 28, 25), 2024: (26, 21, 28, 25), 2025: (26, 21, 28, 20), 2026: (26, 21, 28, 20)}
def s4():
    im, d = base("5-Year Blueprint: Questions per Section", "Compiled from published exam analyses (coaching institutes); small variations reported")
    cols = ["Year", "VALR", "DM", "QADI", "Part 1", "GK"]
    colc = [FG, C["VALR"], C["DM"], C["QADI"], FG, C["GK"]]
    xs = [140, 440, 720, 1000, 1300, 1600]
    y = 260
    d.rounded_rectangle([100, y - 20, 1820, y + 70], 16, fill=PANEL)
    for x, c, cc in zip(xs, cols, colc): d.text((x, y), c, font=font(42, True), fill=cc)
    y += 110
    for yr, (v, dm, q, gk) in DATA.items():
        row = [str(yr), str(v), str(dm), str(q), str(v + dm + q), str(gk)]
        for i, (x, t) in enumerate(zip(xs, row)):
            hl = (yr == 2023 and i == 2) or (yr == 2025 and i == 5)
            d.text((x, y), t, font=font(46, True if i == 0 or hl else False), fill=(255, 214, 102) if hl else FG)
        d.line([100, y + 80, 1820, y + 80], fill=PANEL, width=2)
        y += 105
    d.text((140, y + 10), "Highlighted: DM had 22 Qs in 2023 (some reports say 21)  |  GK cut from 25 to 20 in 2025", font=font(30), fill=MUTED)
    return im
scene(s4, "This is the five year blueprint. Look how stable it is. Verbal and Logical Reasoning has had twenty six questions every year. Quant and D I has had twenty eight every year. Decision Making has had twenty one, with twenty two reported in 2023. The only visible change is General Knowledge, which dropped from twenty five questions to twenty in 2025. So the structure is predictable. What changes is difficulty and the type of sets.")

# 5 stacked bars
def s5():
    im, d = base("Weight of Each Section in Part 1", "Share of the ~75 questions that decide your percentile")
    x0, y0, bw = 380, 260, 1300
    for i, (yr, (v, dm, q, gk)) in enumerate(DATA.items()):
        y = y0 + i * 125; tot = v + dm + q; x = x0
        d.text((140, y + 22), str(yr), font=font(46, True), fill=FG)
        for k, val in (("VALR", v), ("DM", dm), ("QADI", q)):
            w = bw * val / tot
            d.rectangle([x, y, x + w - 4, y + 90], fill=C[k])
            d.text((x + w / 2, y + 45), f"{val}  ({val / tot:.0%})", font=font(32, True), fill=BG, anchor="mm")
            x += w
    ly = y0 + 5 * 125 + 30
    for i, (k, t) in enumerate((("VALR", "Verbal & Logical Reasoning"), ("DM", "Decision Making"), ("QADI", "Quant & DI"))):
        lx = 380 + i * 470
        d.rectangle([lx, ly, lx + 36, ly + 36], fill=C[k]); d.text((lx + 52, ly), t, font=font(30), fill=FG)
    return im
scene(s5, "As a share of part one, Quant and D I is the biggest block at about thirty seven percent, Verbal and Logical Reasoning is about thirty five percent, and Decision Making is about twenty eight percent. But do not read this as importance alone. Decision Making is usually the most scoring section, while Quant is where most candidates lose time.")

# 6 difficulty heatmap
LV = {"E-M": ((80, 170, 120), "Easy-Mod"), "M": ((200, 170, 70), "Moderate"), "M-D": ((225, 125, 60), "Mod-Diff"), "D": ((210, 70, 70), "Difficult")}
DIFF = {2022: ("M", "E-M", "M-D"), 2023: ("M", "M", "D"), 2024: ("M", "E-M", "M-D"), 2025: ("M", "M", "M-D"), 2026: ("M", "E-M", "D")}
NOTE = {2022: "Moderate-difficult overall", 2023: "RCs hardest in VALR; good score ~35", 2024: "Lengthier paper; no quant-DM set",
        2025: "Lengthy DM caselets; DI tougher", 2026: "QA and DI both tougher than 2025"}
def s6():
    im, d = base("Difficulty Trend, Section by Section", "Consensus of published analyses; individual institutes' ratings differ")
    xs = [380, 700, 1020]
    for x, k in zip(xs, ("VALR", "DM", "QADI")): d.text((x + 140, 265), k, font=font(40, True), fill=C[k], anchor="mm")
    d.text((1360, 250), "What stood out", font=font(34, True), fill=MUTED)
    for i, yr in enumerate(DIFF):
        y = 320 + i * 118
        d.text((140, y + 30), str(yr), font=font(44, True), fill=FG)
        for x, lv in zip(xs, DIFF[yr]):
            col, lab = LV[lv]
            d.rounded_rectangle([x, y, x + 280, y + 100], 16, fill=col)
            d.text((x + 140, y + 50), lab, font=font(32, True), fill=(20, 20, 20), anchor="mm")
        d.text((1360, y + 32), NOTE[yr], font=font(28), fill=FG)
    return im
scene(s6, "Now the difficulty trend. Verbal and Logical Reasoning has stayed moderate, with reading comprehension often the hardest part. Decision Making has stayed easy to moderate, though in 2025 the caselets were long. Quant and D I is the clear trouble spot: moderate to difficult every year, and in 2026 both the quant and the D I portions were reported as tougher than 2025. Note that coaching institutes rate difficulty differently, so treat this as a consensus view.")

# 7 VALR
def hbar(d, items, col, x=1060, y=270, maxv=16, w=700):
    for lab, val, txt in items:
        d.text((x, y), lab, font=font(30), fill=FG)
        d.rounded_rectangle([x, y + 44, x + max(30, w * val / maxv), y + 84], 10, fill=col)
        d.text((x + max(30, w * val / maxv) + 16, y + 48), txt, font=font(28, True), fill=col)
        y += 115
def s7():
    im, d = base("Section 1: Verbal & Logical Reasoning (26 Qs)", "Blueprint across 2022 - 2026", C["VALR"])
    bullets(d, ["Reading Comprehension dominates: about 5-6 passages, roughly 15 questions",
                "Expect abstract, philosophical passages, and often a poem-based passage (2024 had a poem by Jayanta Mahapatra)",
                "Remaining ~11: critical reasoning, para-jumbles / odd sentence, vocabulary and usage",
                "Level: moderate every year; RCs decide the score",
                "Good attempt: about 13-15 questions"], width=900, dot=C["VALR"], size=34)
    hbar(d, [("Reading Comprehension", 15, "~15"), ("Critical Reasoning", 4, "~3-5"), ("Para-jumbles / Odd one", 3, "~2-4"), ("Vocabulary & Usage", 3, "~2-4")], C["VALR"])
    d.text((1060, 760), "Approximate split; varies by year", font=font(24), fill=MUTED)
    return im
scene(s7, "Section one: Verbal and Logical Reasoning, twenty six questions. Reading comprehension dominates, with about five to six passages and roughly fifteen questions. The passages are abstract and philosophical, and X A T likes poetry: 2024 had a poem by Jayanta Mahapatra. The remaining eleven or so are critical reasoning, para jumbles or odd sentence out, and vocabulary and usage. The level has been moderate every year, and a good attempt is about thirteen to fifteen questions.")

# 8 DM
def s8():
    im, d = base("Section 2: Decision Making (21-22 Qs)", "XAT's signature section", C["DM"])
    bullets(d, ["Built from about 7-9 caselets of 2-4 questions each, plus a few standalone questions",
                "Themes: business dilemmas, HR and workplace conflicts, ethics, stakeholder trade-offs, policy situations",
                "Occasional quantitative / arrangement-style DM set (none in 2024)",
                "Level: easy-moderate; 2025 caselets were longer",
                "Good attempt: about 12-14 questions with high accuracy"], width=1000, dot=C["DM"], size=34)
    card(d, [1180, 250, 1820, 830], "How to think", ["1. Who are the stakeholders?", "2. Is it ethical and legal?", "3. Long-term over short-term", "4. Solve the root cause,", "    not just the symptom", "5. Avoid extreme options"], C["DM"], bs=30)
    return im
scene(s8, "Section two: Decision Making, X A T's signature section, with twenty one or twenty two questions. It is built from about seven to nine caselets of two to four questions each, plus a few standalone questions. The themes are business dilemmas, workplace conflicts, ethics, and stakeholder trade offs. Sometimes there is a quantitative or arrangement style set, though 2024 had none. The level is usually easy to moderate. Think about stakeholders, ethics, the long term, and the root cause, and avoid extreme options. A good attempt is about twelve to fourteen questions with high accuracy.")

# 9 QADI
def s9():
    im, d = base("Section 3: Quant & Data Interpretation (28 Qs)", "The toughest and most time-consuming section", C["QADI"])
    bullets(d, ["Roughly 19-21 Quant + 7-9 DI (2026: 19 QA + 9 DI)",
                "Arithmetic carries the most weight; algebra and geometry are next",
                "DI: 2-3 sets of tables, charts or caselets, often calculation-heavy",
                "Level: moderate-difficult to difficult every year; hardest in 2026",
                "Good attempt: about 11-14 questions (estimates vary)"], width=960, dot=C["QADI"], size=34)
    hbar(d, [("Arithmetic", 9, "~8-9"), ("Algebra", 6, "~5-6"), ("Geometry & Mensuration", 4, "~3-4"), ("Number System", 3, "~2-3"), ("Modern Maths (P&C, Prob.)", 3, "~2-3"), ("Data Interpretation", 8, "~7-9")], C["QADI"], maxv=11, w=600, y=250)
    d.text((1060, 950), "Approximate topic split", font=font(24), fill=MUTED)
    return im
scene(s9, "Section three: Quantitative Ability and Data Interpretation, twenty eight questions. That is roughly nineteen to twenty one quant questions and seven to nine D I questions. In 2026 it was nineteen and nine. Arithmetic carries the most weight, followed by algebra and geometry, with a few from number system and modern maths. D I comes as two or three calculation heavy sets. This section has been moderate to difficult every year and was the hardest in 2026. A good attempt is about eleven to fourteen questions, though estimates vary.")

# 10 Trends
def s10():
    im, d = base("Five-Year Trends: What the Blueprint Tells Us", None, (255, 214, 102))
    bullets(d, ["Structure is locked: 26 / 21 / 28 in Part 1 for five straight years",
                "GK shrank from 25 to 20 questions from 2025 onwards",
                "Quant & DI keeps getting harder; DI sets are becoming calculation-heavy",
                "Decision Making stays the most scoring section, but caselets are getting longer",
                "VALR is stable: RC-heavy, abstract passages, poetry is a recurring feature",
                "Papers are lengthy; time management matters more than raw difficulty"], dot=(255, 214, 102), y=210, size=38)
    return im
scene(s10, "So what does the five year blueprint tell us? The structure is locked at twenty six, twenty one, and twenty eight. General Knowledge shrank to twenty questions from 2025. Quant and D I keeps getting harder, Decision Making stays the most scoring section though caselets are getting longer, and Verbal stays reading comprehension heavy with recurring poetry. Above all, the papers are lengthy, so time management matters more than raw difficulty.")

# 11 Strategy
def s11():
    im, d = base("Exam-Day Strategy", "A plan built on the blueprint", (255, 214, 102))
    plan = [("DM", "Decision Making", "~50 min", "Bank marks first"), ("VALR", "Verbal & LR", "~55 min", "RC + quick VA"), ("QADI", "Quant & DI", "~65 min", "Pick your battles")]
    for i, (k, t, m, n) in enumerate(plan):
        x = 100 + i * 590
        d.rounded_rectangle([x, 240, x + 540, 560], 24, fill=PANEL)
        d.text((x + 40, 270), f"{i + 1}. {t}", font=font(40, True), fill=C[k])
        d.text((x + 40, 350), m, font=font(76, True), fill=FG)
        d.text((x + 40, 470), n, font=font(32), fill=MUTED)
    bullets(d, ["Order is personal: start with your strongest section to build momentum",
                "Attempt enough to stay within 8 blanks where you reasonably can, but never guess blindly",
                "Read the daily news for GK: it is quick marks for the final shortlist"], y=620, size=34, dot=(255, 214, 102))
    return im
scene(s11, "Here is a simple exam day plan. Start with Decision Making for about fifty minutes to bank marks. Then Verbal and Logical Reasoning for about fifty five minutes. Then Quant and D I for about sixty five minutes, picking your battles. The order is personal, so start with your strongest section. Keep the eight blank rule in mind, but never guess blindly. And read the news daily for General Knowledge.")

# 12 Close
def s12():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for i, k in enumerate(["VALR", "DM", "QADI", "GK"]):
        d.rectangle([i * W // 4, H - 14, (i + 1) * W // 4, H], fill=C[k])
    d.text((W // 2, 380), "26  +  21  +  28", font=font(130, True), fill=FG, anchor="mm")
    d.text((W // 2, 520), "A stable pattern. A predictable blueprint. Prepare accordingly.", font=font(46), fill=MUTED, anchor="mm")
    d.text((W // 2, 760), "Figures compiled from published XAT analyses (IMS, Career Launcher, PW, Careers360, Collegedunia).", font=font(26), fill=MUTED, anchor="mm")
    d.text((W // 2, 805), "Always confirm the current pattern on the official XAT website.", font=font(26), fill=MUTED, anchor="mm")
    return im
scene(s12, "To sum up: twenty six, plus twenty one, plus twenty eight. A stable pattern and a predictable blueprint. Prepare for each section accordingly, and always confirm the latest pattern on the official X A T website. All the best!")

parts = []
for i, (fn, text) in enumerate(scenes):
    png, wav, mp4 = f"{OUT}/s{i:02d}.png", f"{OUT}/s{i:02d}.wav", f"{OUT}/s{i:02d}.mp4"
    fn().save(png)
    subprocess.run(["espeak-ng", "-v", "mb-us2", "-s", "148", "-g", "4", "-w", wav, text], check=True)
    with wave.open(wav) as w: dur = w.getnframes() / w.getframerate()
    total = dur + 1.4
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", wav,
                    "-af", "adelay=500|500,apad", "-t", f"{total:.2f}",
                    "-vf", f"fade=t=in:st=0:d=0.4,fade=t=out:st={total - 0.4:.2f}:d=0.4,format=yuv420p",
                    "-c:v", "libx264", "-r", "30", "-tune", "stillimage", "-c:a", "aac", "-ar", "44100", "-ac", "2", mp4], check=True)
    parts.append(mp4); print(i, round(total, 1))
with open(f"{OUT}/list.txt", "w") as f: f.writelines(f"file '{p}'\n" for p in parts)
final = "/home/user/test-project/XAT_Pattern_5yr_Blueprint.mp4"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt", "-c", "copy", "-movflags", "+faststart", final], check=True)
print("done", final)
