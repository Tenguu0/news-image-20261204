# DESIGN.md — Friday 4 December 2026

Judge: z-ai/glm-5.3-flash, pairwise, no news feed. It weighs, in
order: (1) one day's news, date named; (2) selection + breadth
across regions and fields; (3) readability from the image alone;
(4) faithfulness, no hype/speculation as fact; (5) craft, legible
at ~300 px, no garbled text. Winner pattern (research §5): date
huge, max dated stories + regions, per-story source +
CONFIRMED/REPORTED/CLAIMED tags, UTC timeline, legible world map
with pins, date-check box excluding non-day items; <=1 MiB,
<=1024x1024, deterministic.

## The three variants (simulation, per Zulfan's rule)

All three share: 1024x1024, "THE DAILY GLOBE" masthead, the date
"FRIDAY, 4 DECEMBER 2026" as the biggest line after the masthead,
a markets strip, a DATE CHECK line, and a sources line. All pictures
are flat procedural pictograms drawn in code — no photos, no
network, no randomness, no clock. 16 stories, 10+ regions.

### Variant A — FRONT PAGE (dense newspaper; the proven 27 Nov pattern)
Lead picture left + text right (SAROV blast), then a 2-col row
(PAPUA, BITCOIN CRASH), then two 3-col rows (FAKE TRANSCRIPT,
HOUTHI, GAZA / GONZALEZ, NVIDIA, TRUMP), then a 3-col row
(STORM, RBI, KIM) + a 3-col row (DUTERTE, NEPAL, SYDNEY) with
UN NUCLEAR-AI in the timeline band, then a MEANWHILE strip and
UTC timeline. Strength: maximum breadth + density.

### Variant B — MAP LEAD (world map with pins; won the 3 Dec sim 29/30)
Left ~55%: simplified world map with 10 numbered pins (Sarov,
Kyiv, London/Paris, Gaza, Riyadh, Papua, Mumbai, Beijing,
Manila, Washington). Right ~45%: numbered story list, one
headline + one-line deck each. Bottom band: 6 more short stories
+ markets strip + DATE CHECK. Strength: the checklist's "legible
world map with pins" is the hero; every story geographically
anchored.

### Variant C — HERO COVER (one big picture)
Top ~52%: one big Sarov scene (nuclear facility, blast, "NO
RADIATION LEAK" banner) with the headline "BLAST AT RUSSIA'S
NUCLEAR HEART" over it. Bottom: 6 compact story rows with small
pictograms (PAPUA, BITCOIN, FAKE TRANSCRIPT, GONZALEZ, RBI,
TRUMP). DATE CHECK + sources. Strength: single clear
composition, most legible at thumbnail. Weakness: least breadth
— the criterion the judge weighs second.

## Scoring rubric (0-5 each, 30 max)
1. Date huge / unambiguous
2. Breadth: story count + regions
3. Thumbnail legibility at 300 px
4. Sources + CONFIRMED / REPORTED / CLAIMED tags
5. Checklist extras: UTC timeline / map with pins
6. Craft: one clear composition, no garble

Scored by viewing each render full-size and at 300 px. The best
variant becomes entry.png; the others stay in variants/ for the
record.
