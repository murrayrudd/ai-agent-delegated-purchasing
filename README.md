# The economics of delegated purchasing: Choice, payment competition, and governance in agentic markets

Replication materials for the working paper by **Murray A. Rudd**, Futures Insight Research Ltd. Four linked computational choice experiments examine the economics of AI purchasing agents: how operator mandates affect payment choices, when choices support monetary valuation, when recurring tradeoffs justify reusable rules, and how agents operate when preferences are unsettled.

Choices were generally predictable, but did not always support reliable monetary valuations. In Study 3, reusable rules reduced reviews by 74% relative to case rulings when the same custody tradeoff arose six times. In Study 4, a one-time extension of purchasing authority reduced consultations from 1,226 to 780 (36.4%) while 2,879 of 2,880 matched executed purchases were identical. The experiments use simulated purchases and, in Studies 3 and 4, simulated operators; they do not establish a population distribution of human preferences or measure actual payment-market shares. No funds were transferred.

## Run the offline replication

Python 3.10 or later is sufficient for Study 4's replay and statistical calculations (verified using Python 3.13.5). To regenerate the quantitative synthesis figures, install the pinned plotting dependencies first. Installation requires internet access, but the replication itself uses archived data and requires no API credentials.

```bash
python -m pip install -r requirements.txt
python scripts/reproduce.py
python scripts/plot_figures.py
```

The three larger binary files are stored in numbered parts to accommodate upload limits. The replay automatically restores their exact original bytes and verifies SHA-256 before proceeding; `python scripts/restore_archives.py` also restores them separately. The replay verifies file checksums, reconstructs the frozen requests, parses the original responses, rebuilds histories and outcomes, and regenerates the 5,000-draw family-bootstrap tables. It also verifies the disjoint pilot and calibration and the selected sample size. Rebuilt files go to `build/`, which is not overwritten. Use `--main-only` to omit the development-stage replay. The plotting command writes Figures 2–5 as PNG, PDF and SVG under `build/figures/`. See [reproduction instructions](docs/reproduction.md) for details and the distinction between original studies and synthesis calculations.

## Find the evidence

The first three studies retain their own complete replication repositories. The versions and immutable commits below identify the research records on which the integrated manuscript relies. This repository adds the previously unpublished fourth experiment and the integrated manuscript's crosswalk, selected numerical inputs and figure code. Original data and code are not duplicated unnecessarily.

| Study | Replication repository | Frozen reference |
| --- | --- | --- |
| 1. Economic choice under operator mandates | [Agent payment choice experiments](https://github.com/murrayrudd/agent-payment-choice-experiments) | [v0.2.0](https://github.com/murrayrudd/agent-payment-choice-experiments/tree/0d0d40649833d90706434eb6a550b4244c8c940a); [working paper](https://doi.org/10.2139/ssrn.7674922) |
| 2. Competition among payment services | [AI agent digital payment competition](https://github.com/murrayrudd/ai-agent-digital-payment-competition) | [v1.0.0, commit a855d9e](https://github.com/murrayrudd/ai-agent-digital-payment-competition/tree/a855d9e79a848b44ef80d63267cac2e2d9a9a5fe); [working paper](https://doi.org/10.2139/ssrn.7730778) |
| 3. The economics of delegated purchasing | [AI agent mandates to rules](https://github.com/murrayrudd/ai-agent-mandates-to-rules) | [v1.0.0, commit 0f7c1b4](https://github.com/murrayrudd/ai-agent-mandates-to-rules/tree/0f7c1b46d7526992791bc2675b618484a7c702a6); [working paper](https://doi.org/10.2139/ssrn.7759530) |
| 4. Unsettled preferences and adaptive delegation | This repository | [Main replication archive](study4/) |

## Study 4: unsettled preferences and adaptive delegation

Each of 60 matched families crosses two simulated operators (fixed or forming preferences), two opening premium orders, and three arrangements (standing mandate, case ruling, reusable permission). The two review arrangements share responses until an express extension of authority separates their mandates. The operating sequences comprise 8,640 purchase opportunities, with a further 720 independent new-offer tests and 1,440 scripted reasoning tests. In total 9,863 physical requests produced 9,861 valid responses. Both invalid first attempts remain in the scheduled denominators. The main run used GPT-6.2 Sol at Medium effort; scripted cases used Medium, High and Extra High. The forming operator's procedure is an explicit experimental construction, not an estimate of human preference formation.

| Stage | Matched families | Physical requests | Scheduled outcomes |
| --- | ---: | ---: | ---: |
| Two-family pilot | 2 | 331 | 360 |
| Calibration | 12 | 1,991 | 2,160 |
| Main | 60 | 9,863 | 10,800 |

The pilot and calibration are independent development observations, excluded from main estimates. Each archive contains its original stage-specific analysis and frozen source. Monetary outcomes in the manuscript are in US dollars; historical machine-readable records use US cents or hundredths of a cent as indicated by their documentation. Consultation and drafting charges are assigned retrospectively. The valuation-based bounds for forming preferences and the bootstrap sampling intervals on their endpoints measure different sources of uncertainty.

## Repository contents

| Location | Contents |
| --- | --- |
| [Study 4 main archive](study4/) | Exact prompts, SQLite request and response journal, frozen simulation and analysis code, menus, plans, checks, tables, and original results brief |
| [Development](development/) | Independent two-family pilot, calibration, preliminary price screens and execution kit |
| [Study 4 summary tables](study4/tables/) | Selected main-study exports and diagnostics; full event-level data remain in the archive |
| [Synthesis tables](tables/) | Manuscript crosswalk and descriptive tables; original source inputs and a map of units |
| [Figures](figures/) | Integrated quantitative figures (2–5) and the Study 4 workflow diagram |
| [Scripts](scripts/) | Offline replication, numerical input verification and figure generation |
| [Manuscript map](docs/manuscript_map.md) | Sources for each study, table and figure |
| [Provenance](docs/provenance.md) | Source versions, file integrity and development history |

## Citation

Please cite the paper and identify replication-package version 1.0.0 and the repository commit used.

> Rudd, M. A. (2026). *The economics of delegated purchasing: Choice, payment competition, and governance in agentic markets*. Working paper, Futures Insight Research Ltd.

The manuscript DOI will be added when assigned by SSRN. This repository has no separate DOI. The manuscript itself is not included in this replication repository.

```bibtex
@unpublished{Rudd2026DelegatedPurchasing,
  author = {Rudd, Murray A.},
  title = {{The economics of delegated purchasing: Choice, payment competition, and governance in agentic markets}},
  year = {2026},
  note = {Working paper, Futures Insight Research Ltd.}
}
```

[CITATION.cff](CITATION.cff) supplies the software metadata and preferred paper citation through GitHub's **Cite this repository** option.

## License

The [MIT License](LICENSE.md) covers original project code and associated software documentation. Archived model-provider responses and third-party materials retain their applicable source terms. See [license scope](LICENSE_SCOPE.md).

## Author

**Murray A. Rudd, Ph.D.** — Institutional economist and policy researcher

- ORCID: [0000-0001-9533-5070](https://orcid.org/0000-0001-9533-5070)
- SSRN: [Author profile](https://papers.ssrn.com/sol3/cf_dev/AbsByAuth.cfm?per_id=5958022)
- Google Scholar: [Profile](https://scholar.google.co.uk/citations?hl=en&user=84qbofEAAAAJ)
