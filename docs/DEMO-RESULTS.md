# Demo results - ONESEARCH-VL

Real output of `python3 run_demo.py`, run Dec 15, 2026 in the workshop.
No vision-language model ran. Image evidence is saved RapidOCR text plus
human-written descriptions; library passages are TF-IDF word matching.

========================================================================
CASE 1/7 - OCR - safe ground and distance - PASS
========================================================================

# Research report - ONESEARCH-VL

**Question:** Where is the safe ground, and what is the distance from Riverside Park?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "EVACUATION / ROUTE / START: RIVERSIDE PARK / FOLLOWBLUE ARROWS / SAFE GROUND: / HILLTOP / SCHOOL / DISTANCE: 800 / METRES / DO NOT CROSS THE BRIDGE" [E1 - image OCR, samples/evacuation-route-map.png]
- "Keep to the marked route and follow the arrows toward the safe ground." [E2 - library passage, library/evacuation-and-flood-guide.md]
- "Running on wet ground causes falls and injuries." [E2 - library passage, library/evacuation-and-flood-guide.md]
- "Evacuation route map from Riverside Park to Hilltop School." [E3 - image description (human-written), samples/images.json -> evacuation-route-map.png]

## Evidence

### E1 - image OCR

- Source: `samples/evacuation-route-map.png`
- About: Evacuation route map from Riverside Park to Hilltop School - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.442 (TF-IDF word matching)
- Text: EVACUATION / ROUTE / START: RIVERSIDE PARK / FOLLOWBLUE ARROWS / SAFE GROUND: / HILLTOP / SCHOOL / DISTANCE: 800 / METRES / DO NOT CROSS THE BRIDGE

### E2 - library passage

- Source: `library/evacuation-and-flood-guide.md`
- About: Walking to safe ground
- Match score: 0.290 (TF-IDF word matching)
- Text: Walk, do not run, when you follow an evacuation route. Running on wet ground causes falls and injuries. Keep to the marked route and follow the arrows toward the safe ground.

### E3 - image description (human-written)

- Source: `samples/images.json -> evacuation-route-map.png`
- About: Evacuation route map from Riverside Park to Hilltop School
- Match score: 0.143 (TF-IDF word matching)
- Text: Evacuation route map from Riverside Park to Hilltop School. A white map panel with a dark blue title band. A pale blue river runs along the bottom edge of the map. Three thick arrows in a strong blue colour point toward the right, each one higher than the one before, showing the walking direction. A green hill shape sits in the top right corner. A red cross mark sits over a small bridge drawing near the bottom right, over the river.

### E4 - image OCR

- Source: `samples/flood-warning-sign.png`
- About: Flood warning sign for the riverside district - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.105 (TF-IDF word matching)
- Text: FLOOD / WARNING / WATER / RLEVEL RISING / MOVE / TO / HIGH / GROUND / NOW / NEXT UPDATE: 18:00 / IN EMERGENCY / CALL / 119

## What could not be determined

Nothing in the question was left uncovered by the sources checked. That means the words of the question were found in the evidence - it is not proof that the answer is complete in the real world.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['image OCR']; expected keywords ['Hilltop School', '800']; expected could-not-determine terms [].
Cited kinds: ['image OCR', 'library passage', 'image description (human-written)', 'image OCR']
Uncovered question words: []

========================================================================
CASE 2/7 - OCR - emergency number and next update - PASS
========================================================================

# Research report - ONESEARCH-VL

**Question:** In an emergency, what do you call, and when is the next flood update?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "FLOOD / WARNING / WATER / RLEVEL RISING / MOVE / TO / HIGH / GROUND / NOW / NEXT UPDATE: 18:00 / IN EMERGENCY / CALL / 119" [E1 - image OCR, samples/flood-warning-sign.png]
- "Official flood updates are given at the time printed on the warning sign." [E2 - library passage, library/evacuation-and-flood-guide.md]
- "Listen to the radio for the next update instead of going back to look at the river." [E2 - library passage, library/evacuation-and-flood-guide.md]
- "In an emergency, call 119 and say where you are." [E3 - library passage, library/evacuation-and-flood-guide.md]
- "Keep the call short so the line stays free for other people in danger." [E3 - library passage, library/evacuation-and-flood-guide.md]

## Evidence

### E1 - image OCR

- Source: `samples/flood-warning-sign.png`
- About: Flood warning sign for the riverside district - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.406 (TF-IDF word matching)
- Text: FLOOD / WARNING / WATER / RLEVEL RISING / MOVE / TO / HIGH / GROUND / NOW / NEXT UPDATE: 18:00 / IN EMERGENCY / CALL / 119

### E2 - library passage

- Source: `library/evacuation-and-flood-guide.md`
- About: Updates
- Match score: 0.398 (TF-IDF word matching)
- Text: Official flood updates are given at the time printed on the warning sign. Listen to the radio for the next update instead of going back to look at the river.

### E3 - library passage

- Source: `library/evacuation-and-flood-guide.md`
- About: Emergency calls
- Match score: 0.354 (TF-IDF word matching)
- Text: In an emergency, call 119 and say where you are. Keep the call short so the line stays free for other people in danger.

### E4 - library passage

- Source: `library/go-bag-guide.md`
- About: Medicine and papers
- Match score: 0.172 (TF-IDF word matching)
- Text: Keep daily medicine in the go bag, with copies of important documents in a waterproof bag. A phone charger keeps your phone alive for emergency calls.

## What could not be determined

Nothing in the question was left uncovered by the sources checked. That means the words of the question were found in the evidence - it is not proof that the answer is complete in the real world.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['image OCR']; expected keywords ['119', '18:00']; expected could-not-determine terms [].
Cited kinds: ['image OCR', 'library passage', 'library passage', 'library passage']
Uncovered question words: []

========================================================================
CASE 3/7 - Description - arrow colour and direction - PASS
========================================================================

# Research report - ONESEARCH-VL

**Question:** What colour are the arrows on the evacuation route map, and where do they point?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "Evacuation route map from Riverside Park to Hilltop School." [E1 - image description (human-written), samples/images.json -> evacuation-route-map.png]
- "Three thick arrows in a strong blue colour point toward the right, each one higher than the one before, showing the walking direction." [E1 - image description (human-written), samples/images.json -> evacuation-route-map.png]
- "EVACUATION / ROUTE / START: RIVERSIDE PARK / FOLLOWBLUE ARROWS / SAFE GROUND: / HILLTOP / SCHOOL / DISTANCE: 800 / METRES / DO NOT CROSS THE BRIDGE" [E2 - image OCR, samples/evacuation-route-map.png]
- "Walk, do not run, when you follow an evacuation route." [E3 - library passage, library/evacuation-and-flood-guide.md]
- "Keep to the marked route and follow the arrows toward the safe ground." [E3 - library passage, library/evacuation-and-flood-guide.md]

## Evidence

### E1 - image description (human-written)

- Source: `samples/images.json -> evacuation-route-map.png`
- About: Evacuation route map from Riverside Park to Hilltop School
- Match score: 0.395 (TF-IDF word matching)
- Text: Evacuation route map from Riverside Park to Hilltop School. A white map panel with a dark blue title band. A pale blue river runs along the bottom edge of the map. Three thick arrows in a strong blue colour point toward the right, each one higher than the one before, showing the walking direction. A green hill shape sits in the top right corner. A red cross mark sits over a small bridge drawing near the bottom right, over the river.

### E2 - image OCR

- Source: `samples/evacuation-route-map.png`
- About: Evacuation route map from Riverside Park to Hilltop School - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.294 (TF-IDF word matching)
- Text: EVACUATION / ROUTE / START: RIVERSIDE PARK / FOLLOWBLUE ARROWS / SAFE GROUND: / HILLTOP / SCHOOL / DISTANCE: 800 / METRES / DO NOT CROSS THE BRIDGE

### E3 - library passage

- Source: `library/evacuation-and-flood-guide.md`
- About: Walking to safe ground
- Match score: 0.224 (TF-IDF word matching)
- Text: Walk, do not run, when you follow an evacuation route. Running on wet ground causes falls and injuries. Keep to the marked route and follow the arrows toward the safe ground.

### E4 - library passage

- Source: `library/evacuation-and-flood-guide.md`
- About: The bridge rule
- Match score: 0.049 (TF-IDF word matching)
- Text: Never cross a bridge over a swollen river during a flood. Flood water can weaken a bridge and hide damage under the surface, and fast water can sweep a person away. Use the hill route instead of the bridge.

## What could not be determined

Nothing in the question was left uncovered by the sources checked. That means the words of the question were found in the evidence - it is not proof that the answer is complete in the real world.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['image description (human-written)']; expected keywords ['blue']; expected could-not-determine terms [].
Cited kinds: ['image description (human-written)', 'image OCR', 'library passage', 'library passage']
Uncovered question words: []

========================================================================
CASE 4/7 - Library - why not cross the bridge - PASS
========================================================================

# Research report - ONESEARCH-VL

**Question:** Why should you not cross the bridge during a flood?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "Never cross a bridge over a swollen river during a flood." [E1 - library passage, library/evacuation-and-flood-guide.md]
- "Flood water can weaken a bridge and hide damage under the surface, and fast water can sweep a person away." [E1 - library passage, library/evacuation-and-flood-guide.md]
- "EVACUATION / ROUTE / START: RIVERSIDE PARK / FOLLOWBLUE ARROWS / SAFE GROUND: / HILLTOP / SCHOOL / DISTANCE: 800 / METRES / DO NOT CROSS THE BRIDGE" [E2 - image OCR, samples/evacuation-route-map.png]
- "A red cross mark sits over a small bridge drawing near the bottom right, over the river." [E3 - image description (human-written), samples/images.json -> evacuation-route-map.png]

## Evidence

### E1 - library passage

- Source: `library/evacuation-and-flood-guide.md`
- About: The bridge rule
- Match score: 0.473 (TF-IDF word matching)
- Text: Never cross a bridge over a swollen river during a flood. Flood water can weaken a bridge and hide damage under the surface, and fast water can sweep a person away. Use the hill route instead of the bridge.

### E2 - image OCR

- Source: `samples/evacuation-route-map.png`
- About: Evacuation route map from Riverside Park to Hilltop School - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.145 (TF-IDF word matching)
- Text: EVACUATION / ROUTE / START: RIVERSIDE PARK / FOLLOWBLUE ARROWS / SAFE GROUND: / HILLTOP / SCHOOL / DISTANCE: 800 / METRES / DO NOT CROSS THE BRIDGE

### E3 - image description (human-written)

- Source: `samples/images.json -> evacuation-route-map.png`
- About: Evacuation route map from Riverside Park to Hilltop School
- Match score: 0.100 (TF-IDF word matching)
- Text: Evacuation route map from Riverside Park to Hilltop School. A white map panel with a dark blue title band. A pale blue river runs along the bottom edge of the map. Three thick arrows in a strong blue colour point toward the right, each one higher than the one before, showing the walking direction. A green hill shape sits in the top right corner. A red cross mark sits over a small bridge drawing near the bottom right, over the river.

### E4 - image OCR

- Source: `samples/flood-warning-sign.png`
- About: Flood warning sign for the riverside district - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.080 (TF-IDF word matching)
- Text: FLOOD / WARNING / WATER / RLEVEL RISING / MOVE / TO / HIGH / GROUND / NOW / NEXT UPDATE: 18:00 / IN EMERGENCY / CALL / 119

## What could not be determined

Nothing in the question was left uncovered by the sources checked. That means the words of the question were found in the evidence - it is not proof that the answer is complete in the real world.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['library passage']; expected keywords ['weaken']; expected could-not-determine terms [].
Cited kinds: ['library passage', 'image OCR', 'image description (human-written)', 'image OCR']
Uncovered question words: []

========================================================================
CASE 5/7 - Mixed OCR + library - go bag water - PASS
========================================================================

# Research report - ONESEARCH-VL

**Question:** How much water for each person is in the go bag checklist, and when should the water be replaced?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "Keep 3 litres of drinking water for each person in the go bag." [E1 - library passage, library/go-bag-guide.md]
- "Check the water every six months and replace it before it goes stale, so the water is replaced in good time." [E1 - library passage, library/go-bag-guide.md]
- "GO / BAG / CHECKLIST / WATER: 3 LITRES / TORCHAND / RADIO / MEDICINE / COPIES / OF DOCUMENTS / PHONE / CHARGER" [E2 - image OCR, samples/go-bag-checklist.png]
- "Go bag checklist poster." [E3 - image description (human-written), samples/images.json -> go-bag-checklist.png]
- "A checklist poster with a green title band." [E3 - image description (human-written), samples/images.json -> go-bag-checklist.png]

## Evidence

### E1 - library passage

- Source: `library/go-bag-guide.md`
- About: Water and food
- Match score: 0.486 (TF-IDF word matching)
- Text: Keep 3 litres of drinking water for each person in the go bag. Check the water every six months and replace it before it goes stale, so the water is replaced in good time.

### E2 - image OCR

- Source: `samples/go-bag-checklist.png`
- About: Go bag checklist poster - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.335 (TF-IDF word matching)
- Text: GO / BAG / CHECKLIST / WATER: 3 LITRES / TORCHAND / RADIO / MEDICINE / COPIES / OF DOCUMENTS / PHONE / CHARGER

### E3 - image description (human-written)

- Source: `samples/images.json -> go-bag-checklist.png`
- About: Go bag checklist poster
- Match score: 0.289 (TF-IDF word matching)
- Text: Go bag checklist poster. A checklist poster with a green title band. Five empty square tick boxes run down the left side, one beside each item on the list. A simple orange backpack drawing sits in the bottom right corner of the poster.

### E4 - library passage

- Source: `library/evacuation-and-flood-guide.md`
- About: Rising water
- Match score: 0.240 (TF-IDF word matching)
- Text: When the water level is rising, move to high ground early. Do not wait to watch the river, because flood water can rise faster than a person can walk.

## What could not be determined

Nothing in the question was left uncovered by the sources checked. That means the words of the question were found in the evidence - it is not proof that the answer is complete in the real world.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['image OCR', 'library passage']; expected keywords ['3 litres', 'six months']; expected could-not-determine terms [].
Cited kinds: ['library passage', 'image OCR', 'image description (human-written)', 'library passage']
Uncovered question words: []

========================================================================
CASE 6/7 - Honest unknown - mayor and tomorrow weather - PASS
========================================================================

# Research report - ONESEARCH-VL

**Question:** What is the name of the mayor of Riverside Park, and what will the weather be tomorrow?

## Answer

This could not be determined from the sources in this small set. No answer is invented. The closest evidence that was checked is listed below, and the missing parts are named in the last section.

## Evidence

### E1 - image OCR

- Source: `samples/evacuation-route-map.png`
- About: Evacuation route map from Riverside Park to Hilltop School - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.143 (TF-IDF word matching)
- Text: EVACUATION / ROUTE / START: RIVERSIDE PARK / FOLLOWBLUE ARROWS / SAFE GROUND: / HILLTOP / SCHOOL / DISTANCE: 800 / METRES / DO NOT CROSS THE BRIDGE

### E2 - image description (human-written)

- Source: `samples/images.json -> evacuation-route-map.png`
- About: Evacuation route map from Riverside Park to Hilltop School
- Match score: 0.098 (TF-IDF word matching)
- Text: Evacuation route map from Riverside Park to Hilltop School. A white map panel with a dark blue title band. A pale blue river runs along the bottom edge of the map. Three thick arrows in a strong blue colour point toward the right, each one higher than the one before, showing the walking direction. A green hill shape sits in the top right corner. A red cross mark sits over a small bridge drawing near the bottom right, over the river.

### E3 - image description (human-written)

- Source: `samples/images.json -> flood-warning-sign.png`
- About: Flood warning sign for the riverside district
- Match score: 0.047 (TF-IDF word matching)
- Text: Flood warning sign for the riverside district. A warning sign with a red title band and a thick red border. A yellow triangle with a black exclamation mark sits at the top right. Dark letters sit on a white background. A blue wave band runs along the bottom edge of the sign.

### E4 - library passage

- Source: `library/evacuation-and-flood-guide.md`
- About: When the shelter opens
- Match score: 0.035 (TF-IDF word matching)
- Text: Hilltop School opens as a shelter as soon as a flood warning is issued for the riverside district. Bring your go bag and register at the school entrance so helpers know you arrived safely.

## What could not be determined

No source in this small set covers these parts of the question: **name**, **mayor**, **weather**, **tomorrow**.

Those parts are left unanswered on purpose. A bigger library, more images, or a person who knows would be needed.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds []; expected keywords []; expected could-not-determine terms ['mayor', 'tomorrow'].
Cited kinds: ['image OCR', 'image description (human-written)', 'image description (human-written)', 'library passage']
Uncovered question words: ['name', 'mayor', 'weather', 'tomorrow']

========================================================================
CASE 7/7 - Partly known - shelter opening, person in charge unknown - PASS
========================================================================

# Research report - ONESEARCH-VL

**Question:** When does Hilltop School open as a shelter, and who is in charge of the shelter?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "Hilltop School opens as a shelter as soon as a flood warning is issued for the riverside district." [E1 - library passage, library/evacuation-and-flood-guide.md]
- "Bring your go bag and register at the school entrance so helpers know you arrived safely." [E1 - library passage, library/evacuation-and-flood-guide.md]
- "EVACUATION / ROUTE / START: RIVERSIDE PARK / FOLLOWBLUE ARROWS / SAFE GROUND: / HILLTOP / SCHOOL / DISTANCE: 800 / METRES / DO NOT CROSS THE BRIDGE" [E2 - image OCR, samples/evacuation-route-map.png]
- "Evacuation route map from Riverside Park to Hilltop School." [E3 - image description (human-written), samples/images.json -> evacuation-route-map.png]

## Evidence

### E1 - library passage

- Source: `library/evacuation-and-flood-guide.md`
- About: When the shelter opens
- Match score: 0.539 (TF-IDF word matching)
- Text: Hilltop School opens as a shelter as soon as a flood warning is issued for the riverside district. Bring your go bag and register at the school entrance so helpers know you arrived safely.

### E2 - image OCR

- Source: `samples/evacuation-route-map.png`
- About: Evacuation route map from Riverside Park to Hilltop School - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.153 (TF-IDF word matching)
- Text: EVACUATION / ROUTE / START: RIVERSIDE PARK / FOLLOWBLUE ARROWS / SAFE GROUND: / HILLTOP / SCHOOL / DISTANCE: 800 / METRES / DO NOT CROSS THE BRIDGE

### E3 - image description (human-written)

- Source: `samples/images.json -> evacuation-route-map.png`
- About: Evacuation route map from Riverside Park to Hilltop School
- Match score: 0.106 (TF-IDF word matching)
- Text: Evacuation route map from Riverside Park to Hilltop School. A white map panel with a dark blue title band. A pale blue river runs along the bottom edge of the map. Three thick arrows in a strong blue colour point toward the right, each one higher than the one before, showing the walking direction. A green hill shape sits in the top right corner. A red cross mark sits over a small bridge drawing near the bottom right, over the river.

## What could not be determined

No source in this small set covers these parts of the question: **charge**.

Those parts are left unanswered on purpose. A bigger library, more images, or a person who knows would be needed.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['library passage']; expected keywords ['as soon as a flood warning is issued']; expected could-not-determine terms ['charge'].
Cited kinds: ['library passage', 'image OCR', 'image description (human-written)']
Uncovered question words: ['charge']

========================================================================
RESULT: 7/7 passed
