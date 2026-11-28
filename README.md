<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/branding/hero.svg">
    <img src="docs/assets/branding/hero.svg" alt="Contact Center New-Hire Intelligence, an open-source Databricks accelerator: a dark banner with three rising learning curves beside the title and four labels, lakehouse, MLflow, AI/BI and Genie, naming the parts it ships." width="100%">
  </picture>
</p>

<h1 align="center">Contact Center New-Hire Intelligence</h1>

<h3 align="center">Shows contact-center leaders when each new-hire cohort becomes production-ready, from four governed tables on Databricks.</h3>
<p align="center"><em>Every learning curve is read beside the volume behind it, and the repository, not a hand-built workspace, deploys all of it.</em></p>

<p align="center"><a href="#five-minute-quickstart"><b>Run the fictional demo</b></a> &nbsp;·&nbsp; <a href="docs/validation_results.md"><b>Check what was actually executed</b></a></p>

<p align="center">
  <a href="https://github.com/soulipaco/contact-center-new-hire-intelligence/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/soulipaco/contact-center-new-hire-intelligence/ci.yml?branch=main&style=flat-square&label=CI&labelColor=1e2a32" alt="CI status"></a>
  <a href="https://github.com/soulipaco/contact-center-new-hire-intelligence/releases"><img src="https://img.shields.io/github/v/release/soulipaco/contact-center-new-hire-intelligence?style=flat-square&labelColor=1e2a32&color=6b5bb5" alt="Latest release"></a>
  <a href="docs/validation_results.md"><img src="https://img.shields.io/badge/Genie_benchmarks-12%2F12_passed-6b5bb5?style=flat-square&labelColor=1e2a32" alt="12 of 12 Genie benchmarks passed"></a>
  <a href="dashboard/contact_center_new_hire_ramp.lvdash.json"><img src="https://img.shields.io/badge/AI%2FBI_dashboard-9_pages_·_74_widgets-6b5bb5?style=flat-square&labelColor=1e2a32" alt="AI/BI dashboard with 9 pages and 74 widgets"></a>
  <a href="docs/quickstart.md"><img src="https://img.shields.io/badge/Python-3.11+-6b5bb5?style=flat-square&logo=python&logoColor=white&labelColor=1e2a32" alt="Python 3.11+"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-6b5bb5?style=flat-square&labelColor=1e2a32" alt="MIT licence"></a>
</p>

> **Turn four governed source tables into a deployable new-hire readiness system:**
> learning curves, volume-aware diagnostics, forecasting, AI/BI, Genie, and evidence-grounded action planning.

<table>
  <tr>
    <td width="33%" valign="top"><b>Executed</b><br><sub>On a live Databricks workspace: curve training, serving views, fail-fast acceptance, the 9-page dashboard (97 recent queries, 0 failed), 12 of 12 Genie benchmarks and one Action Intelligence run. An independent customer-shaped rehearsal: 150,034 observations, 288 curve candidates, exactly 72 winners.</sub></td>
    <td width="34%" valign="top"><b>Not executed, and it says so</b><br><sub>Schedules are deployed paused until a production owner enables them; Action Intelligence stays paused until its endpoints pass a manual run, and customer mode ships with it switched off. No keyboard, screen-reader or contrast test of the dashboard has been run.</sub></td>
    <td width="33%" valign="top"><b>Not claimed</b><br><sub>No performance guarantee for a new customer dataset. Driver regressions are descriptive, not causal. No WCAG conformance and no Six Sigma certification. The roadmap is directional, not a delivery promise.</sub></td>
  </tr>
</table>

<p align="center"><sub><a href="#five-minute-quickstart">Five-minute quickstart</a> · <a href="#a-look-inside">Product tour</a> · <a href="#how-it-works">Architecture</a> · <a href="#evidence-and-validation">Validation evidence</a> · <a href="docs/roadmap.md">Roadmap</a></sub></p>

## What this solves

Contact-center leaders rarely lack KPI data. They lack a defensible way to answer the questions behind it:

- When does a new-hire cohort become production-ready?
- Is apparent improvement a learning effect, or simply a change in handled volume?
- Which cohorts are outside expected process variation?
- How reliable is the modeled target date—and what should an operator do next?

This accelerator turns daily KPI observations, agent assignments, targets, and training classes into a governed Databricks product. The repository—not a manually configured workspace—is the source of truth for the lakehouse, models, semantic metadata, dashboard, Genie space, workflows, and optional Action Intelligence.

```mermaid
flowchart LR
    A["4 customer inputs"] --> B["Governed lakehouse"]
    B --> C["Learning + volume models"]
    C --> D["AI/BI + Genie"]
    D --> E["Operational action"]
```

Use the deterministic fictional demo, or map your own Unity Catalog tables to the same canonical contracts without editing downstream analytics.

<a id="product-tour"></a>

## A look inside

Four pages of the deployed AI/BI dashboard, captured in the workspace during the [visual audit](docs/dashboard_visual_audit.md).

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/assets/dashboard/01-executive-summary.png" alt="The Executive Summary page of the deployed dashboard: service program, cohort, KPI and date filters above four readiness cards (new hires represented, average days to target, static and training target attainment) and a target-attainment trend by tenure week, so the operating picture comes before the analysis." width="100%"><br>
      <b>1. Executive readiness</b><br>
      <sub>Read the operating picture first: target attainment, modeled ramp timing, process yield, cohort breakdowns, and global filters.</sub>
    </td>
    <td width="50%" valign="top">
      <img src="docs/assets/dashboard/02-learning-and-volume.png" alt="The Learning and Volume page: cards for the selected model's fit and average days to target above the observed and selected learning curves climbing toward the target index, next to average weekly volume per agent by tenure week, so improvement is read together with the production exposure behind it." width="100%"><br>
      <b>2. Learning and production volume</b><br>
      <sub>Compare observed performance with the selected learning curve while keeping weekly and cumulative production exposure in view.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/assets/dashboard/04-drivers-and-regression.png" alt="The Drivers and Regression page: KPI performance plotted against tenure and against volume with fitted regression lines and correlation cards, presented as descriptive relationships rather than causes." width="100%"><br>
      <b>3. KPI drivers and regression</b><br>
      <sub>Inspect the descriptive relationship between KPI performance, tenure, and volume—including fitted series and correlation context—without presenting correlation as causation.</sub>
    </td>
    <td width="50%" valign="top">
      <img src="docs/assets/dashboard/03-process-control.png" alt="The Process Control page: cards for adverse signals beyond three sigma, first-pass yield and defects per million opportunities, above a direction-aware control chart and readiness defects by KPI, separating expected variation from exceptions." width="100%"><br>
      <b>4. Lean Six Sigma and process control</b><br>
      <sub>Use direction-aware control limits, first-pass yield, DPMO, and z-score/IQR diagnostics to distinguish expected variation from exceptions worth investigating.</sub>
    </td>
  </tr>
</table>

### From analysis to action

<img src="docs/assets/branding/intelligence-loop.svg" alt="Three cards in a row show how analysis becomes action: forecast with a Prophet outlook of six future periods and an 80% interval, ask with a Databricks Genie space over governed sources and an executable benchmark suite, and act with optional Action Intelligence that combines research and a retrieved playbook into a persisted, reviewable history." width="100%">

| Capability | What ships in the repository |
|---|---|
| **Forecasting** | Six-month Prophet scenarios with point forecasts and 80% uncertainty intervals. |
| **Databricks Genie** | Five governed semantic sources, reusable measures and filters, example SQL, and 12 executable benchmarks. |
| **Action Intelligence** | An optional, reviewable workflow that combines Genie Deep Research with retrieved operating-playbook context and persists action-plan history to Delta. |

All dashboard screenshots use independently generated fictional customer data. They are presentation evidence, not fabricated mockups. See the [visual audit](docs/dashboard_visual_audit.md) for scope and limitations.

### Recorded walkthrough

<a href="docs/assets/demo/product-walkthrough.mp4">
  <img src="docs/assets/demo/product-walkthrough-preview.gif" alt="A preview of the narrated product walkthrough, which moves from the four governed inputs through the dashboard pages to forecasting and governed action; select it to play the full video." width="100%">
</a>

[Watch the 2:54 walkthrough](docs/assets/demo/product-walkthrough.mp4) · [Read the captions](docs/assets/demo/product-walkthrough.srt) · [Use the live-demo script](docs/portfolio_walkthrough.md)

<a id="architecture"></a>

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/how-it-works-dark.svg">
  <img src="docs/img/how-it-works-light.svg" alt="How four governed tables become a readiness system. Observations, assignments, targets and training classes are mapped to canonical contracts; the CLI validates the mappings and renders a reviewable Databricks Asset Bundle; the lakehouse builds a Bronze adapter, Silver SCD2 history and Gold metrics with sigma bands and volume reliability; four learning-curve families are fitted per cohort and KPI with winners in MLflow, and Prophet forecasts six months with an 80% band; governed views, five of them for Genie, pass fail-fast acceptance checks. They feed the 9-page AI/BI dashboard over 16 datasets, a Genie space with 5 tables and 12 benchmark questions, and optional Action Intelligence. Configuration validation, the Genie and dashboard rebuild, a privacy scan and 5 artifact contract tests run on every push." width="100%">
</picture>

<details>
<summary>The same architecture as a Mermaid chart</summary>

```mermaid
flowchart TB
    subgraph Inputs["Bring your own governed data"]
        O["Daily observations"]
        A["Agent assignments"]
        T["KPI targets"]
        C["Training classes"]
    end

    subgraph Build["Generated deployment"]
        CFG["4 table names + column mappings"]
        CLI["Validate + build CLI"]
        DAB["Databricks Asset Bundle"]
        CFG --> CLI --> DAB
    end

    subgraph Lakehouse["Unity Catalog lakehouse"]
        BR["Bronze adapters"] --> SI["Silver typed facts + SCD2"]
        SI --> GO["Gold metrics + reliability + sigma"]
        GO --> LC["4-family learning curves"]
        GO --> PF["Prophet forecasts"]
        LC --> ML["MLflow + UC portfolio model"]
        GO --> SV["Governed serving views"]
        ML --> SV
        PF --> SV
    end

    subgraph Experience["Decision surfaces"]
        DB["AI/BI dashboard"]
        GE["Genie space"]
        AI["Optional Action Intelligence"]
        GE --> AI
    end

    O & A & T & C --> CFG
    DAB --> BR
    DAB --> DB
    DAB --> GE
    SV --> DB
    SV --> GE
    SV --> AI
```

</details>

The build command writes a reviewable, deployable repository under `build/<project-name>/`. It renders customer namespaces, creates the canonical Bronze adapter, and includes only the enabled bundle resources. Detailed object grains, serving contracts, and workflow dependencies are documented in [architecture and orchestration](docs/architecture.md).

## Key capabilities

| Layer | Included capability |
|---|---|
| **Lakehouse** | Deterministic fictional ingestion or customer adapter; Bronze/Silver/Gold; SCD2 assignments; effective-dated targets; weighted metrics; fail-fast data-quality gates. |
| **Learning curves** | Linear, logarithmic, exponential, and power candidates per cohort/KPI; fit-quality context; governed winner packaging with MLflow and Unity Catalog lineage. |
| **Volume and drivers** | Cumulative volume, reliability quartiles, tenure/KPI and volume/KPI regression views, and volume-aware interpretation. |
| **Process excellence** | Direction-aware 1/2/3 sigma bands, first-pass yield, DPMO, z-score and IQR outliers. |
| **Forecasting** | Monthly actuals plus six future Prophet periods and ordered 80% intervals. |
| **Decision experience** | Nine-page AI/BI dashboard, native Genie semantic module, and optional grounded-action workflow. |
| **Platform engineering** | Databricks Asset Bundle resources, paused development schedules, generator-driven artifacts, privacy gates, contract tests, and clean-room customer rehearsal. |

## Bring your own data

Customer mode requires four three-level Unity Catalog table names and canonical-to-source column mappings:

| Input | Required grain | Role |
|---|---|---|
| Daily observations | Agent × KPI × day | Performance, numerator/denominator, and handled volume |
| Agent assignments | Agent × effective snapshot | Program, cohort, channel, site, market, and language history |
| KPI targets | Program × cohort × KPI × effective version | Direction, target, and display behavior |
| Training classes | Cohort | Class dates and curriculum context |

```powershell
python scripts/project/cli.py init --output config/my-project.yml
# Edit four table names and their column mappings.
python scripts/project/cli.py validate --config config/my-project.yml
python scripts/project/cli.py build --config config/my-project.yml
```

The generated `lakehouse/generated/00_customer_adapter.sql` is designed for review before deployment. Downstream Silver, Gold, ML, dashboard, and Genie modules remain unchanged. Start with the [data contracts](docs/data_contracts.md), [configuration reference](docs/configuration.md), and [independent fictional customer example](examples/fictional_customer/README.md).

## Five-minute quickstart

### Prerequisites

- Python 3.11 or later
- Databricks CLI 1.3.0 or later with an authenticated profile
- Unity Catalog, Serverless Jobs, AI/BI, Genie, and a SQL warehouse
- Permission to create the configured schemas, tables, models, jobs, and presentation resources

Vector Search and a model-serving endpoint are needed only when optional Action Intelligence is enabled.

### Validate and build the fictional demo

```powershell
git clone https://github.com/soulipaco/contact-center-new-hire-intelligence.git
cd contact-center-new-hire-intelligence
python -m pip install -r requirements.txt
python scripts/project/cli.py validate
python scripts/project/cli.py build --config config/project.yml
```

### Validate, deploy, and run in Databricks

```powershell
cd build/contact-center-new-hire-intelligence
python scripts/quality/validate_repository.py
databricks bundle validate -t dev --profile <profile> --var warehouse_id=<warehouse-id>
databricks bundle deploy -t dev --profile <profile> --var warehouse_id=<warehouse-id>
databricks bundle run bootstrap_portfolio -t dev --profile <profile> --var warehouse_id=<warehouse-id>
```

This is the shortest path, not a substitute for deployment review. Read the full [quickstart](docs/quickstart.md), [deployment guide](docs/deployment.md), and [privacy boundary](docs/privacy.md) before using customer data.

## Evidence and validation

The public release contract records both local source gates and live Databricks evidence. It deliberately omits workspace URLs, object IDs, run IDs, raw generated SQL, and conversation identifiers.

| Evidence surface | Verified result |
|---|---|
| Local generation | Demo and customer configurations, Genie materialization, dashboard generation, privacy scan, compilation, playbook generation, and artifact contract tests passed. |
| Independent customer-shaped rehearsal | 150,034 KPI observations reached the generated adapter; 288 learning-curve candidates produced exactly 72 winners; 144 future forecast rows were created. |
| Genie evaluation | 12 benchmark questions passed their source-specific semantic gates. |
| AI/BI | Nine pages rendered against 16 governed datasets; recent dashboard-query inspection recorded no failures. |
| Declarative deployment | The post-deploy plan converged with six managed resources unchanged. |
| Action Intelligence | The optional three-task pipeline completed and persisted an evidence-grounded action plan in the validated demonstration. |

These are recorded validation results for the published release—not performance guarantees for a new customer dataset. Review the [validation results](docs/validation_results.md), [acceptance matrix](docs/acceptance.md), and [privacy contract](docs/privacy.md) for definitions and caveats.

## Repository structure

```text
.
├── contracts/                       # canonical input contracts
├── config/                          # demo and customer project configuration
├── lakehouse/notebooks/             # Bronze → Silver → Gold → ML → serving
├── dashboard/                       # generated AI/BI dashboard source
├── genie/                           # metadata, instructions, benchmarks, artifact
├── action_intelligence/             # optional RAG and action-plan workflow
├── infrastructure/databricks/       # jobs, dashboard, and Genie bundle resources
├── scripts/project/                 # init, validate, adapter, and build CLI
├── scripts/quality/                 # repository and privacy gates
├── examples/fictional_customer/     # independent BYOD clean-room proof
├── tests/                           # artifact-contract tests
├── docs/                            # architecture, operations, evidence, adoption
└── databricks.yml                   # bundle entry point
```

Module guides: [lakehouse](lakehouse/README.md) · [dashboard](dashboard/README.md) · [Genie](genie/README.md) · [Action Intelligence](action_intelligence/README.md) · [infrastructure](infrastructure/README.md)

## Roadmap

The next adoption-focused milestones include broader source compatibility, upgrade checks, reusable integration fixtures, and a repeatable end-to-end demo recording. See the [public roadmap](docs/roadmap.md) for the directional plan and compatibility expectations.

## The stack

| | Its part here |
|---|---|
| ![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white) ![PyYAML](https://img.shields.io/badge/PyYAML-config-1e2a32?style=flat-square) | The project CLI (`init`, `validate`, `build`), the Genie and dashboard generators and the repository gates; configuration and contracts are YAML. |
| ![Databricks](https://img.shields.io/badge/Databricks-Asset_Bundles_·_Unity_Catalog-FF3621?style=flat-square&logo=databricks&logoColor=white) | The deployment target: one bundle deploys the jobs, dashboard and Genie space; Unity Catalog holds the source tables, the medallion schemas and the portfolio model. |
| ![Apache Spark](https://img.shields.io/badge/Spark-SQL_·_PySpark-E25A1C?style=flat-square&logo=apachespark&logoColor=white) ![Delta Lake](https://img.shields.io/badge/Delta_Lake-tables-1e2a32?style=flat-square) | The Bronze, Silver and Gold notebooks, the serving views, the fail-fast acceptance checks and the action-plan history. |
| ![MLflow](https://img.shields.io/badge/MLflow-curve_candidates-0194E2?style=flat-square&logo=mlflow&logoColor=white) | Every learning-curve candidate is a run; the winners are packaged in one registered Unity Catalog model. |
| ![Prophet](https://img.shields.io/badge/Prophet-forecasts-1e2a32?style=flat-square) | Six future monthly periods per program and KPI, with 80% intervals. |
| ![AI/BI](https://img.shields.io/badge/AI%2FBI-dashboard-FF3621?style=flat-square&logo=databricks&logoColor=white) ![Genie](https://img.shields.io/badge/Genie-space-FF3621?style=flat-square&logo=databricks&logoColor=white) | The decision surfaces: the generated nine-page dashboard and the governed Genie space with its benchmark suite. |
| ![Vector Search](https://img.shields.io/badge/Vector_Search-optional-1e2a32?style=flat-square&logo=databricks&logoColor=white) ![ReportLab](https://img.shields.io/badge/ReportLab_·_pypdf-playbook_PDF-1e2a32?style=flat-square) | Optional Action Intelligence: the operating playbook is generated as a PDF, chunked, indexed and retrieved for grounded action plans. |
| ![pytest](https://img.shields.io/badge/pytest-contract_tests-0A9EDC?style=flat-square&logo=pytest&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-2088FF?style=flat-square&logo=githubactions&logoColor=white) | Configuration validation, the Genie and dashboard rebuild, the privacy scan and the artifact contract tests on every push. |

The "How it works" figure is drawn by [`docs/brand/build.py`](docs/brand/build.py), which reads every count in it from the repository (contracts, notebooks, the serialized Genie space, the dashboard definition and the tests), so it cannot drift from what ships.

## Contributing

Contributions are welcome around adapters, semantic contracts, analytics quality, documentation, and deployment portability. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request; KPI-semantic changes must state their grain, weighting, direction, target behavior, and dashboard impact.

For sensitive findings, follow the [security policy](SECURITY.md) rather than opening a public issue. Community participation is covered by the [code of conduct](CODE_OF_CONDUCT.md).

## License

Licensed under the [MIT License](LICENSE).
