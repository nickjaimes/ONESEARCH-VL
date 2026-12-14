# ONESEARCH-VL

Deep research over images, at demonstration scale: ask a question about the
sample pictures, and get a research report where every claim is quoted from
its source — and what could not be determined is named plainly.

## Status

**Demonstration — small scale.**

This is our own small implementation, written from scratch in pure Python
(standard library only for the research engine). No upstream code is copied
into this repository. It proves the research-report pipeline end to end on a
tiny sample set; it is not the upstream model and does not claim to be.

**No vision-language model (VLM) runs in this workshop or in this demo.**
Nothing here "sees" a picture. The only machine reading of the pixels is OCR
text recognition. Everything else about the images comes from descriptions
written by a person.

## What works

- **3 original sample images** in `samples/`, drawn with Pillow for this demo
  (an invented evacuation-route map, a flood-warning sign, and a go-bag
  checklist poster — demonstration pictures, not official guidance).
- **Three kinds of evidence, every item cited by file name** — 15 evidence
  items in total:
  1. **Image OCR** — text read from the pictures by RapidOCR in a real run on
     Dec 15, 2026, saved in `samples/images.json` with line-by-line
     confidence (10 + 13 + 11 lines read; confidence 0.93–0.999). The demo
     uses this saved OCR text by default and says so in every report;
     `--ocr` re-runs RapidOCR live when it is installed (tested).
  2. **Image descriptions** — captions and descriptions in
     `samples/images.json`, honestly labelled as **human-written, not
     vision-model output**.
  3. **Library passages** — 9 passages from 2 short original documents in
     `library/`, retrieved by TF-IDF word matching (adapted from our own
     RAG-ANYTHING retrieval core).
- **A research report** (Markdown) for each question, with three sections:
  **Answer** (extractive — composed only from quoted evidence, each quote
  cited), **Evidence** (each item with kind, source file, and match score),
  and **What could not be determined** (question words no source covers are
  named; if most of the question is uncovered, the report refuses to invent
  an answer).
- **A real demo:** `run_demo.py` asks 7 prepared questions — 2 answered from
  OCR, 1 from a human-written description, 1 from the library, 1 mixed
  OCR + library, 1 the sources cannot answer (mayor / tomorrow's weather),
  and 1 partly known (shelter opening known, person in charge unknown).
  In the run recorded on Dec 15, 2026, **7/7 passed**. Full real output:
  `docs/DEMO-RESULTS.md`.

## How to run

```bash
python3 research.py "Where is the safe ground, and what is the distance from Riverside Park?"
python3 research.py --out report.md "Why should you not cross the bridge during a flood?"
python3 research.py --list-samples
python3 run_demo.py
python3 research.py --ocr "In an emergency, what do you call?"   # needs rapidocr-onnxruntime
python3 research.py --make-samples                              # regenerates the PNGs, needs Pillow
```

`research.py` and `run_demo.py` need nothing beyond Python 3's standard
library for the normal path (saved OCR text). RapidOCR and Pillow are free,
open-source tools, needed only for the optional `--ocr` and `--make-samples`
paths. If you change the words on an image, re-run OCR — the saved OCR text
belongs to the images as shipped.

## Honest ceilings

- **No VLM.** Visual grounding is limited to OCR text plus the human-written
  sample descriptions. A question about something in a picture that is
  neither printed text nor in the written description cannot be answered.
- **Descriptions are human-written.** They are not produced by any vision
  model, and the demo labels them that way in every report.
- **Extractive, not generative.** The answer quotes evidence; no language
  model writes new facts. If a passage is not retrieved, it is not in the
  answer.
- **Word-matching retrieval.** TF-IDF matches words, so a question phrased
  with very different words from the sources may miss, and the
  could-not-determine check works by uncovered question words — a simple,
  honest signal, not true understanding.
- **OCR is imperfect.** The saved real OCR joins some words
  (`FOLLOWBLUE ARROWS`) and misreads one fragment (`RLEVEL RISING`). Those
  errors are kept as read, not cleaned up, so the evidence stays true.
- **Tiny, invented sample set.** 3 images and 9 library passages about an
  invented riverside district. This proves the pipeline; it is not a
  research system over real photographs, and video is out of scope.

## The QUENNE direction

A research scout for the crew: point it at a photograph or a frame of film
and let it gather grounded facts. It stands in the same line as the fleet's
own MULTIMODAL-EAGLE-EYE work. For SAFEWAY GUARDIAN, the same shape could
one day research a photographed evacuation sign or hazard notice and answer
only from cited evidence — naming what it cannot determine instead of
guessing, which is exactly what a guardian must do.

## Upstream credit

This foundation studies and prepares around an open-source work that is
**not ours**:

- **Upstream project:** OneSearch-VL
- **Upstream home:** https://github.com/appletea233/OneSearch-VL
- **Upstream license:** Apache License 2.0

All credit for the upstream work belongs to its authors. No upstream code is
copied into this repository, and nothing here presents their work as ours.
Before any future use, the upstream license must be read and followed in full.

## In this repository

- `research.py` — the research engine + CLI (evidence loading, TF-IDF
  retrieval, report composition, optional live OCR, sample-image drawing)
- `run_demo.py` — the 7-question demo with PASS/FAIL checks
- `samples/` — 3 original PNG sample images + `images.json` (human-written
  descriptions and the saved real OCR output)
- `library/` — 2 short original documents (evacuation and flood guide, go bag guide)
- `docs/DEMO-RESULTS.md` — the full real output of the demo run
- `docs/WAVE-PLAN.md` — the Wave 2 plan, with the true results added

---

*Founded by Nick Santiago · QUENNE Initiative · December 14, 2026.
Demonstration edition built December 15, 2026.*
