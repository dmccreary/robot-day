# Session Log: learning-graph-generator v1.07

**Date:** 2026-12-12
**Repository:** robot-day
**Request:** Scan all markdown files in the repo, list the 400 most important concepts (explicit or inferred), and build a learning graph.

## Tool Versions

| Program | Version |
|---|---|
| learning-graph-generator skill | 1.07 |
| csv-to-json.py | 1.05 |
| analyze-graph.py | unversioned (copied from skill 1.07) |
| taxonomy-distribution.py | unversioned (copied from skill 1.07) |
| validate-learning-graph.py | unversioned (copied from skill 1.07) |
| add-taxonomy.py | copied but not used (taxonomy was assigned when the CSV was built) |
| Python | conda env `mkdocs` |

## Steps

1. **Source scan.** Read all 87 markdown files under `docs/` (about 51,000 words), including activities, kits, the H-Bridge Simulator lessons, the stations guide, prompts, lesson plans, appendices and the mascot character sheet.
2. **Course description assessment.** `docs/course-description.md` had no `quality_score`. It scored **34/100**: no prerequisites, no topics excluded and no Bloom's Taxonomy outcomes. Because the user asked for concepts from all markdown files, the full site was used as the concept source and generation continued. Report: `docs/learning-graph/course-description-assessment.md`.
3. **Concept enumeration.** Selected 400 concepts (all labels 32 characters or fewer, Title Case, no commas). Earlier prompt experiments in `docs/prompts/learning-graph/concept-enumeration.md` (200-concept lists from three LLMs) were reviewed. Their event-generic concepts were replaced with concepts grounded in the site's actual kits and lessons.
4. **Dependencies and taxonomy.** Dependencies and a TaxonomyID were assigned for each concept. A validation script checked for duplicate labels, label length, missing dependency references, self-dependencies and cycles (Kahn topological sort) before writing `learning-graph.csv`.
5. **Quality analysis.** `python analyze-graph.py learning-graph.csv quality-metrics.md`
6. **Taxonomy files.** Wrote `taxonomy-names.json`, `color-config.json` and `metadata.json`.
7. **JSON generation.** `python csv-to-json.py learning-graph.csv learning-graph.json color-config.json metadata.json taxonomy-names.json`
8. **Schema validation.** `python validate-learning-graph.py learning-graph.json learning-graph-schema.json` passed.
9. **Distribution report.** `python taxonomy-distribution.py learning-graph.csv taxonomy-distribution.md taxonomy-names.json`
10. **Navigation.** Added a Learning Graph section to `mkdocs.yml` after Scaling. Confirmed `navigation.tabs` is not present. Test build into a scratch directory succeeded with no warnings for the new pages.

## Results

| Metric | Value |
|---|---|
| Concepts | 400 |
| Edges | 677 |
| Foundational concepts | 9 (Robot, STEM, Energy, Force, Light, Human Senses, Computer, Measurement, Magnet) |
| Terminal nodes | 104 (26.0%) |
| Orphaned nodes | 0 |
| Connected components | 1 |
| Average dependencies per concept | 1.73 |
| Longest chain | 20 (Energy to Room Layout) |
| Taxonomy categories | 15 (largest: PROG at 11.8%) |
| Graph quality score | 85 / 100 |

**Top concepts by Concept Impact Score (CIS):** Energy (2566), Electricity (1543), Electric Charge (1542), Robot (804), Voltage (776), Electric Current (764), Robot Parts (746), Computer (441), STEM (360), Computational Thinking (279). All are foundational, which confirms the edge direction is correct.

**Top concepts by indegree:** Sensor (13), Electric Current (11), Voltage (11), STEM (8), Computer Program (8), Variable (8), Distance Sensor (8), Robot Day (8).

## Quality Score Rationale (85/100)

- Valid DAG, single connected component, no orphans: strong
- Terminal node percentage (26%) is in the healthy 5 to 40% range
- CIS ranking puts foundational concepts on top
- 162 concepts (40%) have only one dependency, so the average of 1.73 dependencies is a little low. Adding a second prerequisite to some single-dependency concepts would strengthen the learning paths.

## Files Created

- `docs/learning-graph/index.md`
- `docs/learning-graph/course-description-assessment.md`
- `docs/learning-graph/concept-list.md`
- `docs/learning-graph/learning-graph.csv`
- `docs/learning-graph/learning-graph.json`
- `docs/learning-graph/quality-metrics.md`
- `docs/learning-graph/concept-taxonomy.md`
- `docs/learning-graph/taxonomy-distribution.md`
- `docs/learning-graph/taxonomy-names.json`
- `docs/learning-graph/color-config.json`
- `docs/learning-graph/metadata.json`
- `docs/learning-graph/*.py` (skill tools)
- `mkdocs.yml` (navigation)
