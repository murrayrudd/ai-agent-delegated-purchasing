# Manuscript-to-evidence map

The section and table identifiers follow the integrated manuscript Draft 12; the later inserted workflow diagram may renumber the numerical figures. The [README](../README.md) links all three frozen earlier-study repositories. URLs below point to the exact versions checked during repository preparation.

| Manuscript material | Evidence |
| --- | --- |
| Sections 3.1 and 4.1 (Study 1) | [Original study data and scripts](https://github.com/murrayrudd/agent-payment-choice-experiments/tree/0d0d40649833d90706434eb6a550b4244c8c940a); [manuscript map](https://github.com/murrayrudd/agent-payment-choice-experiments/blob/0d0d40649833d90706434eb6a550b4244c8c940a/docs/manuscript_map.md) |
| Sections 3.2 and 4.2 (Study 2) | [Original archive, data and scripts](https://github.com/murrayrudd/ai-agent-digital-payment-competition/tree/a855d9e79a848b44ef80d63267cac2e2d9a9a5fe); [manuscript map](https://github.com/murrayrudd/ai-agent-digital-payment-competition/blob/a855d9e79a848b44ef80d63267cac2e2d9a9a5fe/docs/manuscript_map.md) |
| Sections 3.3 and 4.3 (Study 3) | [Design, responses, results and replay](https://github.com/murrayrudd/ai-agent-mandates-to-rules/tree/0f7c1b46d7526992791bc2675b618484a7c702a6); [data guide](https://github.com/murrayrudd/ai-agent-mandates-to-rules/blob/0f7c1b46d7526992791bc2675b618484a7c702a6/docs/data-guide.md) |
| Section 3.4 (Study 4) | [Main archive](../study4/): `run_plan.json`, `study/design.py`, `study/prices.json`, `study/bridge.json`, `study/providers.py`, `study/summarize.py`, `verify_main.py`; [pilot and calibration](../development/) for design and prospective sizing |
| Section 4.4 (Study 4) | Main archive: `main.sqlite`, `main_analysis.json`, `main_readout.json`, `tables/sequences.csv`, `tables/probes.csv`, `tables/calls.csv`, `supplement/`; selected [summary tables](../study4/tables/) |
| Tables 1–2 | [Study design crosswalk and governance arrangements](../tables/manuscript/) |
| Table 3 | [Execution and response checks](../tables/manuscript/table-3.csv); source audits in each study; [Study 4 audit](../study4/audit.json) |
| Table 4 | [Losses and reviews](../tables/manuscript/table-4.csv), from [Study 3 original table](https://github.com/murrayrudd/ai-agent-mandates-to-rules/blob/0f7c1b46d7526992791bc2675b618484a7c702a6/results/manuscript/table_3_loss_and_reviews.csv), with US cents converted to USD |
| Figure 1 | Conceptual diagram; no numerical input |
| Figure 2 (scenario shares) | [Study 2 scenario table](../tables/source/study2-scenario-table.csv); the original [Table 12](https://github.com/murrayrudd/ai-agent-digital-payment-competition/blob/a855d9e79a848b44ef80d63267cac2e2d9a9a5fe/tables/manuscript/table-12.csv) |
| Figure 3 (cost curves) | [Study 3 sequence outcomes](../tables/source/study3-sequence-outcomes.csv); L converted from cents to USD; charges of $0.04 advance and $0.02 contingent drafting |
| Figure 4 (order effects) | [Study 4 opening-order cells](../tables/source/study4-opening_order_by_pair.csv); rates use 45 scheduled offers per operator/order/pair |
| Figure 5 (break-even) | [Study 4 thresholds and endpoint sampling intervals](../tables/source/study4-break_even_cents_per_review.csv), converted from cents to USD |
| Study 4 workflow figure | [SVG](../figures/Study4_workflow.svg) and PNG (restored from the numbered parts in [figures](../figures/)) |

[Plot script](../scripts/plot_figures.py) generates the four numerical figures. The original full data, analysis and protocol for Studies 1–3 remain in their respective repositories, rather than being replaced by these extracts.
