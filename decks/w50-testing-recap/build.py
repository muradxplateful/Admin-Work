"""W50 creative testing recap: the five concepts that went live on Dec 8, 2026.
Source for every number: ClickUp Creative Pipeline (Owner = Murad), ad set names dated 08.12.26.
Run: python build.py out/W50-Testing-Recap
"""
import os, sys
KIT = "/root/.claude/plugins/synced/53971c3b-1dd9-4f0c-9d23-dba344974d65_3cfb79d7-f51d-4d8a-b49b-117cb15f2a86/plateful-presentations-v2/skills/plateful-presentations-v2/scripts"
sys.path.insert(0, KIT)
from deck import *

d = Deck("W50 creative testing recap", accent="store")
SEC = "Creative testing"

# (display name, product, funnel, format, angle, persona, awareness, story type, ads)
CONCEPTS = [
    ("Chef Ranks", "JVS", "TOF", "Podcast", "Expert rates your storage", "Bulk buyer", "Problem aware", "Expert", 8),
    ("Diner Owner Hack", "BVS", "TOF", "AI Avatar", "Restaurant insider", "Budget food stretcher", "Problem aware", "Expert", 7),
    ("Sealer Test", "BVS", "MOF", "AI Avatar", "I tested them all so you don't have to", "Bulk buyer", "Solution aware", "Comparison", 6),
    ("Wrapping the Wrong Sealer", "BVS", "MOF", "Cinematic", "Small enough that Mom will use it", "Bulk buyer", "Solution aware", "Gifting", 4),
    ("We're Moving Warehouses", "BVS", "BOF", "AI Avatar", "Reason-why sale", "Budget-conscious family", "Product aware", "Special sale", 7),
]
TOTAL = sum(c[-1] for c in CONCEPTS)   # 32

# 1. Cover
d.add(cover("Creative testing, December 2026",
            ["Five concepts across", "the whole funnel."],
            "Plateful creative, W50 recap",
            subline="What went live on Meta on December 8, and the range of ideas it covered."),
      notes="This is a recap of the five new concepts that launched on December 8 (ISO week 50). "
            "The source is the ClickUp Creative Pipeline: tasks I own that were marked complete with ad set names dated 08.12.26.")

# 2. The batch in numbers
els = slide_base("Five new concepts went live on December 8", section=SEC, topic="Overview")
els.append(eyebrow(MARGIN, 232, "The batch"))
s, bottom = stat_row(MARGIN, 300, CONTENT_R - MARGIN, [
    ("5", "concepts", "all new concepts, no iterations"),
    (str(TOTAL), "ads", "one ad per hook, plus a no-hook cut"),
    ("3", "stages", "top, middle and bottom of funnel"),
    ("3", "formats", "AI Avatar, Podcast and Cinematic")],
    source="Source: ClickUp Creative Pipeline, ad sets named 08.12.26 (December 8, 2026).", size=48.0)
els += s
c, _ = check_line(MARGIN, 452, ["Meta", "US audience, 18+", "Family Kitchen Guide page"])
els += c
d.add(els, notes="Five ad sets, one per concept, all launched December 8. Each hook is its own ad, and every concept "
                 "also has a no-hook cut that starts at the body. All five ran on the Family Kitchen Guide page, US, 18+.")

# 3. Funnel stages
els = slide_base("Every stage of the funnel got at least one concept",
                 "Concepts and ads by funnel stage, with the awareness level each stage targeted.",
                 section=SEC, topic="Funnel stages")
stages = [("TOF", "Top of funnel", "Problem aware"), ("MOF", "Middle of funnel", "Solution aware"),
          ("BOF", "Bottom of funnel", "Product aware")]
cw, gap, cy, ch = (CONTENT_R - MARGIN - 40) / 3, 20.0, 136.0, 364.0
for k, (code, name, aware) in enumerate(stages):
    x = MARGIN + k * (cw + gap)
    ix, iw = x + 22, cw - 44
    els.append(card(x, cy, cw, ch))
    b, _ = badge(ix, cy + 22, code, size=8.5, h=19.0)
    els += b
    els.append(T(ix, cy + 76, name, FAV, 20.0, BLACK))
    els.append(T(ix, cy + 98, aware, FAV, 12.5, G3))
    els.append(L(ix, cy + 118, ix + iw, cy + 118, HAIR, 0.75))
    yy = cy + 146
    stage_ads = 0
    for c in CONCEPTS:
        if c[2] != code: continue
        stage_ads += c[-1]
        els.append(T(ix, yy, c[0], FAV, 15.0, BLACK))
        els.append(mono(ix, yy + 18, f"{c[1]}  ·  {c[3]}  ·  {c[-1]} ads", 8.0, G3))
        yy += 54
    s, _ = big_stat(ix, cy + 300, str(stage_ads), " ads", None, size=34.0)
    els += s
    els.append(R(ix, cy + 318, iw, 6, GRAY, radius=1.5))
    els.append(R(ix, cy + 318, iw * stage_ads / TOTAL, 6, BLACK, radius=1.5))
    els.append(mono(ix, cy + 342, f"{round(100 * stage_ads / TOTAL)}% of the {TOTAL} ads", 8.0, G3))
d.add(els, notes="TOF had two problem-aware concepts built on an expert voice (Chef Ranks and Diner Owner Hack), 15 ads. "
                 "MOF had two solution-aware concepts (Sealer Test, a comparison, and Wrapping the Wrong Sealer, a gifting drama), 10 ads. "
                 "BOF had one product-aware offer concept (We're Moving Warehouses, a reason-why sale), 7 ads. "
                 "Percentages: 15/32 = 47%, 10/32 = 31%, 7/32 = 22% (rounded).")

# 4. The five concepts
els = slide_base("The five concepts side by side",
                 "Ordered from top to bottom of funnel. Angle and persona as briefed in ClickUp.",
                 section=SEC, topic="Concepts")
n = len(CONCEPTS)
gap = 12.0
cw = (CONTENT_R - MARGIN - gap * (n - 1)) / n
cy, ch = 136.0, 364.0
for k, (name, prod, fun, fmt, angle, persona, aware, story, ads) in enumerate(CONCEPTS):
    x = MARGIN + k * (cw + gap)
    ix, iw = x + 14, cw - 28
    els.append(card(x, cy, cw, ch))
    b, bw = badge(ix, cy + 16, fun, size=8.0, h=18.0)
    els += b
    t, _ = tag(ix + bw + 6, cy + 16, prod, size=8.0, h=18.0)
    els += t
    els.append(T(ix, cy + 64, name, FAV, 16.0, BLACK, maxw=iw, pitch=19.0))
    els.append(L(ix, cy + 108, ix + iw, cy + 108, HAIR, 0.75))
    rows = [("Format", fmt, cy + 130), ("Angle", angle, cy + 178), ("Persona", persona, cy + 250)]
    for lab, val, base in rows:
        els.append(mono(ix, base, lab, 7.5, G3))
        els.append(T(ix, base + 16, val, FAV, 12.0, BLACK, maxw=iw, pitch=14.5))
    s, _ = big_stat(ix, cy + 344, str(ads), " ads", None, size=30.0)
    els += s
d.add(els, notes="Concept names in ClickUp: ChefRanksAd, DinerOwnerHackAd, SealerTestAd, WrappingTheWrongSealerAd, WereMovingWarehousesAd. "
                 "Chef Ranks is the only JVS concept. Wrapping the Wrong Sealer is a cinematic, fully AI two-sibling gift drama. "
                 "Diner Owner Hack, Sealer Test and We're Moving Warehouses are AI Avatar.")

# 5. The range
els = slide_base("The batch tested a range of formats, angles and buyers",
                 "Values from the ad names. The middle number counts distinct values; ×2 means two concepts used it.",
                 section=SEC, topic="Range tested")
dims = [
    ("Funnel stage", ["TOF ×2", "MOF ×2", "BOF ×1"]),
    ("Awareness", ["Problem aware ×2", "Solution aware ×2", "Product aware ×1"]),
    ("Format", ["AI Avatar ×3", "Podcast ×1", "Cinematic (full AI) ×1"]),
    ("Story type", ["Expert ×2", "Comparison ×1", "Gifting ×1", "Special sale ×1"]),
    ("Pain point", ["Food goes bad ×2", "Vacuum machine ×2", "Price ×1"]),
    ("Persona", ["Bulk buyer ×3", "Budget food stretcher ×1", "Budget-conscious family ×1"]),
    ("Product", ["Bag vacuum sealer ×4", "Jar vacuum sealer ×1"]),
]
ry = 132.0
for k, (lab, vals) in enumerate(dims):
    els.append(mono(MARGIN, ry + 21, lab, 8.5, G3))
    els.append(T(MARGIN + 120, ry + 22, str(len(vals)), FAV, 15.0, BLACK))
    c, _ = chips(COL2, ry + 8, vals, CONTENT_R - COL2, size=8.5, h=20.0)
    els += c
    if k < len(dims) - 1:
        els.append(L(MARGIN, ry + 40, CONTENT_R, ry + 40, HAIR, 0.75))
    ry += 50
d.add(els, notes="The middle number is how many distinct values were tested on that dimension. "
                 "Persona: bulk buyer covers BVSBulkBuyer (Sealer Test, Wrapping) and JVSBulkBuyer (Chef Ranks). "
                 "Pain point and story type come from the ad names (VacuumMachine, FoodGoesBad, Price; Expert, Comparison, Gifting, SpecialSale).")

# 6. Ads per concept
els = slide_base("Every concept went out with several hooks",
                 "Ads per concept. Each hook is its own ad, plus one no-hook cut per concept.",
                 section=SEC, topic="Hooks")
vals = [c[-1] for c in CONCEPTS]
labs = ["Chef Ranks", "Diner Owner", "Sealer Test", "Wrapping", "Warehouses"]
bars, ax = bar_chart(100, 700, 170, 440, vals, labs, 10, ticks=(2, 4, 6, 8, 10), highlight_from=0,
                     values_on_top=True)
els += bars
els.append(card(752, 160, 154, 290, fill=GRAY))
els.append(eyebrow(768, 188, "Totals", G3, 8.5))
s, _ = big_stat(768, 246, str(TOTAL), " ads", "across five ad sets", size=40.0, maxw=124)
els += s
els.append(L(768, 290, 890, 290, HAIR, 0.75))
s, _ = big_stat(768, 346, "6.4", " ads", "per concept on average", size=40.0, maxw=124)
els += s
d.add(els, notes="Chef Ranks had the most variations (7 interviewer hooks plus a no-hook cut). Wrapping the Wrong Sealer had the fewest "
                 "(3 dialogue hooks plus a no-hook cut). Average: 32 / 5 = 6.4.", chart=True)

# 7. Gaps and what's next
els = slide_base("What this batch didn't cover, and what comes next", section=SEC, topic="Next")
els.append(eyebrow(MARGIN, 160, "Not tested in this batch"))
p, _ = numbered_points(MARGIN, 200, [
    ("Only one JVS concept", "Four of the five concepts were for the bag vacuum sealer."),
    ("No unaware or most-aware ads", "Awareness ran from problem aware to product aware."),
    ("No UGC or B-roll", "Formats were AI Avatar, Podcast and Cinematic only.")], maxw=380)
els += p
els.append(card(480, 136, 426, 300, fill=GRAY))
els.append(eyebrow(506, 176, "In production, W50"))
els.append(T(506, 214, ["Ten more concepts have", "launch dates this week."], FAV, 22.0, BLACK, pitch=27.0))
els.append(T(506, 272, "1 in review, 3 in progress, 6 to do.", FAV, 12.5, G3))
c, _ = chips(506, 296, ["Chef Competition", "Talking Storage", "Day by Day POV", "Vietnam Vet Founder",
                        "Cartoon Root Cause", "Call-In Show", "Diner Storage Versus",
                        "Kids Turned Parents Voice Note", "Drawing Board Sealers", "Too Expensive Founder"],
             374, size=8.0, h=20.0, fill=WHITE)
els += c
d.add(els, notes="The gaps are observations from this batch only, not from the whole account. "
                 "The ten W50 concepts have launch dates between December 8 and 15 but have not launched yet. "
                 "Status as of December 15: Chef Competition in review; Talking Storage, Day by Day POV and Vietnam Vet Founder in progress; the other six to do. "
                 "Results are not in this deck: the Meta and Triple Whale connectors need to be signed in again before performance can be pulled.")

# 8. Close
d.add(closing(["Results come next."], "Plateful creative, W50 recap"),
      notes="Next step: pull spend, CPA and ROAS per concept once the Meta and Triple Whale connections are restored.")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out/W50-Testing-Recap"
    for p in d.save(out):
        print("wrote", p)
