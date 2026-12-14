#!/usr/bin/env python3
"""
ONESEARCH-VL - demonstration edition, small scale.
Our own small implementation, written from scratch. No upstream code is used.
Pure Python standard library for the research engine (Pillow is needed only
to regenerate the sample images; RapidOCR only for the optional --ocr re-run).

What it does:
- Takes a research question about the sample images in samples/.
- Gathers three kinds of evidence, each cited by file name:
  1. OCR text read from the images (saved in samples/images.json from a real
     RapidOCR run; use --ocr to re-run OCR live if RapidOCR is installed),
  2. human-written image descriptions in samples/images.json - written by a
     person, NOT produced by a vision model,
  3. retrieved passages from the small text library in library/ (TF-IDF).
- Writes a research report: an extractive Answer composed only from quoted
  evidence, the Evidence list with citations, and an explicit
  "What could not be determined" section.

Honest ceiling, stated plainly: NO vision-language model (VLM) runs in this
workshop or in this demo. Nothing here "sees" a picture. The only machine
reading of the pixels is OCR text recognition. Everything else about the
images comes from the human-written descriptions.

Usage:
  python3 research.py "your research question"
  python3 research.py --out report.md "your research question"
  python3 research.py --ocr "your question"   # re-run RapidOCR live first
  python3 research.py --list-samples
  python3 research.py --make-samples         # regenerate sample PNGs (Pillow)
"""
import argparse, json, math, os, re, sys
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
SAMPLES = os.path.join(BASE, "samples")
LIBRARY = os.path.join(BASE, "library")
APP_NAME = "ONESEARCH-VL"
TAGLINE = "deep research over images - OCR text, human-written descriptions, and a small library, every claim cited"

STOP = set("""a an the is are was were be been of to in on at for and or by with from as it its
this that these those what which who whom when where how why can do does did should would will
i you we they he she not no do much many about into per than then there here if but so
image images picture photo shown show shows according tell give known available described""".split())

def stem(t):
    if len(t) > 4 and t.endswith("ies"):
        return t[:-3] + "y"
    if len(t) > 3 and t.endswith("s") and not t.endswith("ss"):
        return t[:-1]
    return t

def tokens(text):
    out = []
    for t in re.findall(r"[a-z0-9]+(?::[0-9]+)?", text.lower()):
        if t in STOP:
            continue
        if len(t) > 1 or t.isdigit():
            out.append(stem(t) if ":" not in t else t)
    return out

# ---------------------------------------------------------------- evidence
def load_evidence(ocr_live=False):
    """Return list of evidence dicts: kind, source, title, text."""
    evidence = []
    with open(os.path.join(SAMPLES, "images.json"), encoding="utf-8") as f:
        images = json.load(f)["images"]
    live_ocr = {}
    if ocr_live:
        live_ocr = run_rapidocr([e["file"] for e in images])
    for e in images:
        if ocr_live:
            ocr_text = live_ocr[e["file"]]
            ocr_note = "OCR re-run live just now with RapidOCR"
        else:
            ocr_text = e["ocr_text"]
            ocr_note = "saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026)"
        evidence.append({
            "kind": "image OCR",
            "source": "samples/" + e["file"],
            "title": e["caption"] + " - text read from the image (" + ocr_note + ")",
            "text": ocr_text,
        })
        evidence.append({
            "kind": "image description (human-written)",
            "source": "samples/images.json -> " + e["file"],
            "title": e["caption"],
            "text": e["caption"] + ". " + e["description"],
        })
    for name in sorted(os.listdir(LIBRARY)):
        if not name.endswith(".md"):
            continue
        heading, buf = "", []
        def flush():
            body = " ".join(x.strip() for x in buf if x.strip())
            if body:
                evidence.append({"kind": "library passage",
                                 "source": "library/" + name,
                                 "title": heading, "text": body})
        for line in open(os.path.join(LIBRARY, name), encoding="utf-8"):
            if line.startswith("#"):
                flush(); buf = []
                heading = line.lstrip("# ").strip()
            else:
                buf.append(line)
        flush()
    return evidence

def run_rapidocr(files):
    try:
        from rapidocr_onnxruntime import RapidOCR
    except ImportError:
        raise SystemExit(
            "RapidOCR is not installed in this Python, so --ocr cannot re-run.\n"
            "Run without --ocr to use the saved OCR text in samples/images.json,\n"
            "or install rapidocr-onnxruntime (free, open source) and try again.")
    engine = RapidOCR()
    out = {}
    for name in files:
        result, _ = engine(os.path.join(SAMPLES, name))
        lines = [r[1] for r in (result or [])]
        out[name] = "\n".join(lines)
    return out

# ---------------------------------------------------------------- retrieval
class Index:
    """Small TF-IDF index (word matching), adapted from our own RAG-ANYTHING."""
    def __init__(self, docs):
        self.docs = docs
        self.N = len(docs)
        df = Counter()
        self.tf = []
        for d in docs:
            c = Counter(tokens(d["title"] + " " + d["text"]))
            self.tf.append(c)
            for t in c:
                df[t] += 1
        self.vocab = set(df)
        self.idf = {t: math.log((self.N + 1) / (n + 1)) + 1.0 for t, n in df.items()}
        self.vecs, self.norms = [], []
        for c in self.tf:
            v = {t: (1 + math.log(n)) * self.idf[t] for t, n in c.items()}
            self.vecs.append(v)
            self.norms.append(math.sqrt(sum(x * x for x in v.values())) or 1.0)

    def search(self, query, top_k=4):
        q = Counter(tokens(query))
        if not q:
            return []
        qv = {t: (1 + math.log(n)) * self.idf.get(t, math.log(self.N + 1) + 1.0)
              for t, n in q.items()}
        qn = math.sqrt(sum(x * x for x in qv.values())) or 1.0
        scored = []
        for i, v in enumerate(self.vecs):
            s = sum(qv[t] * v.get(t, 0.0) for t in qv) / (qn * self.norms[i])
            if s > 0.03:
                scored.append((s, i))
        scored.sort(reverse=True)
        return [(s, self.docs[i]) for s, i in scored[:top_k]]

# ---------------------------------------------------------------- report
def best_lines(text, query_tokens, limit=2):
    """Pick the lines/sentences of an evidence text that best match the question."""
    parts = []
    for chunk in text.splitlines():
        parts.extend(p.strip() for p in re.split(r"(?<=[.!?])\s+", chunk) if p.strip())
    if not parts:
        return []
    scored = []
    for i, p in enumerate(parts):
        overlap = len(set(tokens(p)) & query_tokens)
        scored.append((overlap, -i, p))
    scored.sort(reverse=True)
    picked = [p for overlap, _, p in scored[:limit] if overlap > 0]
    return picked or parts[:1]

def research(question, ocr_live=False):
    """Return (report_markdown, info_dict) for one research question."""
    evidence = load_evidence(ocr_live=ocr_live)
    idx = Index(evidence)
    results = idx.search(question, top_k=4)
    q_tokens = tokens(question)
    q_set = set(q_tokens)
    uncovered = [t for t in dict.fromkeys(q_tokens) if t not in idx.vocab]
    uncovered_ratio = (len(uncovered) / len(q_set)) if q_set else 1.0
    cannot_answer = (not results) or uncovered_ratio >= 0.5

    lines = []
    lines.append("# Research report - " + APP_NAME)
    lines.append("")
    lines.append("**Question:** " + question)
    lines.append("")
    lines.append("## Answer")
    lines.append("")
    if cannot_answer:
        lines.append("This could not be determined from the sources in this small set. "
                     "No answer is invented. The closest evidence that was checked is "
                     "listed below, and the missing parts are named in the last section.")
    else:
        lines.append("Composed only from the quoted evidence below (extractive - "
                     "no generative model writes this answer):")
        lines.append("")
        for n, (score, d) in enumerate(results[:3], 1):
            if d["kind"] == "image OCR":
                # OCR evidence is short sign/map text: quote it whole.
                picked_lines = [" / ".join(x.strip() for x in d["text"].splitlines()
                                           if x.strip())]
            else:
                picked_lines = best_lines(d["text"], q_set, limit=2)
            for picked in picked_lines:
                lines.append('- "%s" [E%d - %s, %s]' % (picked, n, d["kind"], d["source"]))
    lines.append("")
    lines.append("## Evidence")
    lines.append("")
    if not results:
        lines.append("No evidence matched the question words.")
    for n, (score, d) in enumerate(results, 1):
        lines.append("### E%d - %s" % (n, d["kind"]))
        lines.append("")
        lines.append("- Source: `%s`" % d["source"])
        lines.append("- About: %s" % d["title"])
        lines.append("- Match score: %.3f (TF-IDF word matching)" % score)
        lines.append("- Text: " + " / ".join(
            x.strip() for x in d["text"].splitlines() if x.strip()))
        lines.append("")
    lines.append("## What could not be determined")
    lines.append("")
    if uncovered:
        lines.append("No source in this small set covers these parts of the question: "
                     + ", ".join("**%s**" % t for t in uncovered) + ".")
        lines.append("")
        lines.append("Those parts are left unanswered on purpose. A bigger library, "
                     "more images, or a person who knows would be needed.")
    else:
        lines.append("Nothing in the question was left uncovered by the sources checked. "
                     "That means the words of the question were found in the evidence - "
                     "it is not proof that the answer is complete in the real world.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("*How this report was made, honestly: no vision-language model (VLM) "
                 "ran. Image evidence is (1) OCR text read from the pictures by "
                 "RapidOCR and (2) descriptions written by a person in "
                 "`samples/images.json` - not vision-model output. Library passages "
                 "were found by TF-IDF word matching. The answer quotes evidence; "
                 "it does not generate new facts.*")
    info = {
        "results": results,
        "kinds": [d["kind"] for _, d in results],
        "sources": [d["source"] for _, d in results],
        "uncovered": uncovered,
        "cannot_answer": cannot_answer,
        "evidence_count": len(evidence),
    }
    return "\n".join(lines) + "\n", info

# ---------------------------------------------------------------- sample art
# Original sample images, drawn with Pillow. Regenerate with --make-samples.
# If you change the words on an image, re-run OCR (--ocr) - the saved OCR text
# in samples/images.json belongs to the images as shipped.
SAMPLE_ART = [{'file': 'evacuation-route-map.png', 'title': 'EVACUATION ROUTE', 'band': (25, 55, 110), 'bg': (255, 255, 255), 'motif': 'route', 'lines': ['START: RIVERSIDE PARK', 'FOLLOW BLUE ARROWS', 'SAFE GROUND: HILLTOP SCHOOL', 'DISTANCE: 800 METRES', 'DO NOT CROSS THE BRIDGE']}, {'file': 'flood-warning-sign.png', 'title': 'FLOOD WARNING', 'band': (190, 40, 40), 'bg': (255, 255, 255), 'motif': 'warning', 'border': (190, 40, 40), 'lines': ['WATER LEVEL RISING', 'MOVE TO HIGH GROUND NOW', 'NEXT UPDATE: 18:00', 'IN EMERGENCY CALL 119']}, {'file': 'go-bag-checklist.png', 'title': 'GO BAG CHECKLIST', 'band': (35, 110, 65), 'bg': (255, 255, 255), 'motif': 'checklist', 'lines': ['WATER: 3 LITRES', 'TORCH AND RADIO', 'MEDICINE', 'COPIES OF DOCUMENTS', 'PHONE CHARGER']}]

def make_samples():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        raise SystemExit("Pillow is not installed in this Python, so the sample "
                         "images cannot be regenerated here. The shipped PNG files "
                         "in samples/ are ready to use as they are.")
    font_dirs = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    bold = next((p for p in font_dirs if os.path.exists(p)), None)
    def font(size):
        return ImageFont.truetype(bold, size) if bold else ImageFont.load_default()
    def draw_words(d, x, y, text, fnt, fill, gap=34):
        # Words are drawn with a wide gap so OCR keeps the words apart.
        for word in text.split():
            d.text((x, y), word, font=fnt, fill=fill)
            x += d.textlength(word, font=fnt) + gap
    os.makedirs(SAMPLES, exist_ok=True)
    for spec in SAMPLE_ART:
        img = Image.new("RGB", (1200, 800), spec["bg"])
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, 1200, 110], fill=spec["band"])
        draw_words(d, 60, 28, spec["title"], font(52), (255, 255, 255), gap=44)
        if spec.get("border"):
            d.rectangle([6, 6, 1193, 793], outline=spec["border"], width=14)
        motif = spec["motif"]
        text_x, text_y = 70, 175
        if motif == "checklist":
            text_x = 150
        if motif == "lanterns":
            text_y = 275
            for i, colour in enumerate([(240, 140, 40), (235, 120, 160),
                                        (245, 200, 60), (90, 180, 110)]):
                cx = 210 + i * 260
                d.line([cx, 110, cx, 150], fill=(80, 80, 80), width=4)
                d.ellipse([cx - 70, 150, cx + 70, 240], fill=colour)
        for i, line in enumerate(spec["lines"]):
            y = text_y + i * 78
            if motif == "checklist":
                d.rectangle([70, y + 4, 112, y + 46], outline=(40, 110, 60), width=5)
            draw_words(d, text_x, y, line, font(40), (25, 25, 35))
        if motif == "route":
            d.rectangle([0, 680, 1200, 800], fill=(140, 200, 235))      # river
            d.ellipse([950, 130, 1180, 300], fill=(120, 190, 120))      # hill
            for i in range(3):                                            # blue arrows, pointing right
                x, y = 925 + i * 15, 500 - i * 95
                d.polygon([(x, y + 20), (x + 110, y + 20), (x + 110, y - 15),
                           (x + 215, y + 45), (x + 110, y + 105),
                           (x + 110, y + 70), (x, y + 70)], fill=(30, 90, 200))
            d.rectangle([980, 700, 1140, 730], fill=(150, 110, 70))      # bridge
            d.line([990, 690, 1130, 760], fill=(210, 40, 40), width=12)  # red cross
            d.line([990, 760, 1130, 690], fill=(210, 40, 40), width=12)
        elif motif == "warning":
            d.polygon([(1030, 140), (1150, 320), (910, 320)], fill=(250, 205, 40),
                      outline=(40, 40, 40), width=6)
            d.text((1012, 215), "!", font=font(72), fill=(40, 40, 40))
            for x in range(0, 1200, 120):                                 # wave band
                d.ellipse([x - 20, 700, x + 140, 820], fill=(70, 150, 220))
        elif motif == "checklist":
            d.rounded_rectangle([950, 540, 1120, 740], radius=45, fill=(240, 140, 40))
            d.rounded_rectangle([985, 620, 1085, 720], radius=25, outline=(160, 85, 20), width=6)
            d.arc([985, 500, 1085, 590], start=180, end=360, fill=(160, 85, 20), width=8)
        elif motif == "festival":
            d.rectangle([900, 160, 1140, 300], fill=(240, 140, 40))      # stage
            d.polygon([(890, 160), (1020, 105), (1150, 160)], fill=(180, 90, 30))
            for r in range(3):                                            # audience dots
                for c in range(6):
                    x, y = 915 + c * 40, 330 + r * 38
                    d.ellipse([x, y, x + 20, y + 20], fill=(90, 90, 160))
            d.rectangle([1000, 480, 1040, 580], fill=(40, 160, 80))      # green cross
            d.rectangle([970, 510, 1070, 550], fill=(40, 160, 80))
            d.rectangle([60, 640, 85, 770], fill=(120, 80, 50))          # entrance gate
            d.rectangle([215, 640, 240, 770], fill=(120, 80, 50))
            d.rectangle([50, 620, 250, 650], fill=(120, 80, 50))
        elif motif == "market":
            d.ellipse([950, 170, 1080, 300], fill=(250, 200, 60))        # mango
            d.arc([900, 330, 1130, 520], start=20, end=160, fill=(250, 220, 70), width=34)
            d.ellipse([950, 530, 1080, 660], fill=(90, 170, 90))         # coconut
        path = os.path.join(SAMPLES, spec["file"])
        img.save(path)
        print("wrote", path)

# ---------------------------------------------------------------- CLI
def main(argv=None):
    p = argparse.ArgumentParser(description=APP_NAME + " - " + TAGLINE)
    p.add_argument("question", nargs="*", help="the research question")
    p.add_argument("--out", help="also write the report to this Markdown file")
    p.add_argument("--ocr", action="store_true",
                   help="re-run RapidOCR live instead of using saved OCR text")
    p.add_argument("--list-samples", action="store_true", help="list sample images")
    p.add_argument("--make-samples", action="store_true",
                   help="regenerate the sample PNG images with Pillow")
    args = p.parse_args(argv)
    if args.make_samples:
        make_samples()
        return 0
    if args.list_samples:
        with open(os.path.join(SAMPLES, "images.json"), encoding="utf-8") as f:
            data = json.load(f)
        print(data["note"])
        for e in data["images"]:
            print("- samples/%s - %s" % (e["file"], e["caption"]))
        return 0
    if not args.question:
        p.print_help()
        return 1
    report, _ = research(" ".join(args.question), ocr_live=args.ocr)
    print(report)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(report)
        print("(report also written to %s)" % args.out, file=sys.stderr)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
