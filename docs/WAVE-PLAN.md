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
