# Wave Plan — ONESEARCH-VL

Part of the **Multimodal Foundations Program** (founder's order, Dec 15, 2026):
build the buildable foundation repositories into working editions, in waves,
honestly labelled at their true scale. Wave 1 (LOCALMIND / PRIVATE-DOCUMENT-QA,
MINICPM-OCR, RAG-ANYTHING) was built first. This repository is **Wave 2**.

## Wave 2 target — demonstration scale

A deep-research-over-images demo, in the direction of upstream OneSearch-VL
(appletea233/OneSearch-VL, Apache License 2.0 — credit stands in the README):

1. Input: one image (a diagram, chart, or scene) from a small sample set.
2. The image is described through honest workshop means: our MINICPM-OCR
   pipeline for any text in the image, plus human-written ground descriptions
   for the samples — the demo will state plainly that no large vision-language
   model runs in this CPU workshop, so visual grounding is limited to OCR text
   and the sample descriptions.
3. Retrieval: the question + image text drive the RAG-ANYTHING retrieval core
   over a small reference library (and, where the run is online, clearly
   labelled web lookups are optional — the offline library path is the
   guaranteed one).
4. Composition: a sourced answer that cites which retrieved passages and which
   image facts each claim rests on.

## Evidence required before any status change

- A recorded run on at least 3 sample images with prepared questions: sources
  retrieved, answer composed, citations checked by hand against the sources.
- README status changes only to what the run proves, labelled
  **"Demonstration — small scale"**.

## Honest ceilings

- No VLM runs here; anything the demo "sees" comes from OCR + written
  descriptions, and the README will say exactly that.
- Video is out of scope for the demo; still images only.

*Plan written Dec 15, 2026. Status remains: foundation — not yet built.*

## True results — Dec 15, 2026

The Wave 2 target above was built and run in the workshop on Dec 15, 2026,
at demonstration scale. This section is the record of what the run proved;
the plan text above is kept as written.

- **Sample images:** 3 original diagrams drawn with Pillow (evacuation-route
  map, flood-warning sign, go-bag checklist poster) in `samples/`.
- **OCR, for real:** RapidOCR (rapidocr-onnxruntime, free/open source) was run
  on all 3 images. It read 10 + 13 + 11 lines, confidence 0.93–0.999. The
  saved output, with per-line confidence, lives in `samples/images.json`;
  the demo uses that saved OCR text by default and says so, and
  `python3 research.py --ocr "question"` re-runs OCR live (tested with the
  OCR venv). Known OCR imperfections are kept as read (`FOLLOWBLUE ARROWS`,
  `RLEVEL RISING`).
- **Descriptions:** human-written captions/descriptions in
  `samples/images.json`, labelled as human-written in every report. No
  vision-language model ran — the honest ceiling in the plan stands exactly
  as written. Video remains out of scope.
- **Retrieval:** TF-IDF word matching (adapted from our own RAG-ANYTHING
  core) over 15 evidence items: 3 image-OCR, 3 human-written descriptions,
  9 library passages from 2 original documents. No web lookup was used; the
  offline library path is the one built and proven.
- **Composition:** each report has Answer (extractive, quoted evidence with
  citations), Evidence (kind + source file + match score), and What could
  not be determined (uncovered question words named; a mostly-uncovered
  question gets an honest refusal instead of an invented answer).
- **Demo run:** `python3 run_demo.py` — 7 prepared questions (2 OCR,
  1 description, 1 library, 1 mixed OCR + library, 1 honestly unanswerable,
  1 partly known), checking expected evidence kind, expected keywords, and
  that the could-not-determine section names the missing part.
  **Result: 7/7 passed.** Full real output: `docs/DEMO-RESULTS.md`.
  Citations were checked by hand against the sources while building.
- **Status now:** **Demonstration — small scale**, as the plan required —
  no claim beyond what this run proves. Next steps, when ordered: real
  photographs instead of drawn samples, a larger library, and one day a
  true vision model where the hardware allows it — each labelled at its
  true scale when it comes.
