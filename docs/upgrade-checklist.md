# Lakehouse upgrade checklist

Statuses are from this workstation and GitHub Actions, not a billed Databricks workspace.

| Requirement | Status |
| --- | --- |
| Actual Databricks workspace connectivity | not-run |
| Unity Catalog catalogs, schemas, permissions and lineage | Local grant stand-in; UC service not-run |
| Delta Lake MERGE and incremental processing | Local MERGE analog; Delta service not-run |
| Auto Loader ingestion | Template only, not-run |
| Lakeflow Declarative Pipelines | Source in `pipelines/`, service not-run |
| Lakeflow Jobs orchestration | not-run |
| Databricks SQL warehouse execution | not-run |
| MLflow experiment tracking and Model Registry | Local file tracking; registry/serving not-run |
| Databricks Model Serving | not-run |
| Databricks Asset Bundles | `resources/databricks.yml` unapplied |
| Terraform deployment automation | `infra/terraform/` unapplied |
| Compute and warehouse cost measurement | Illustrative assumptions |
| Data-quality expectations and reconciliation | Local rules measured |
| PII masking and row-level access controls | Local grants + email mask measured |
| Performance comparisons at 100K and 1M records | Pandas scale path; Spark SQL warehouse not-run |
| Improved refund-model experiments using held-out datasets | Balanced challenger; frozen production rule unchanged |
| Customer discovery and architecture workshop documentation | `docs/discovery-brief.md`, `docs/workshop.md` |
| Business acceptance criteria and deployment readiness gates | `docs/acceptance-criteria.md`, `gates` CLI |
| GitHub Actions integration and regression tests | Existing `ci.yml` plus new unit tests |
