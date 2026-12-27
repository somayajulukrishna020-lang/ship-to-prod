Ship to Prod
============

How code, ML models and LLM apps get to production, and how teams keep them healthy once they're there. Written for **Python developer, ML engineer and AI engineer** roles.

> *Welcome to the platform team at Dalal Desk Securities, a fictional broking firm. Your first job is to ship the firm's trade P&L service to production without breaking anything. Later the same service grows a fraud model, and then an LLM assistant that answers questions on SEBI circulars. Every chapter adds the next layer.*

## How every chapter works

1. **The problem.** What the desk needs, in business terms.
2. **The naive way.** What most people try first.
3. **Why it fails.** The bug, the outage or the cost it causes.
4. **The better way.** What production teams actually do, and why.
5. **Prod checks.** What this chapter adds to the [prod-readiness checklist](prod-readiness-checklist.md).
6. **Exercises.** You build it yourself.
7. **Interview questions.** With the answer an interviewer wants to hear.

Code marked `# extra code –` is plumbing. Read it, but the core ideas live in the rest.

## Chapters

| Part | Ch | Chapter | Lesson |
|---|---|---|---|
| **A. Python engineering** | 00 | [The basement: Linux, networking, YAML](chapters/00_basement/README.md) | ✅ |
| | 01 | [A modern Python project](chapters/01_modern_python_project/README.md) | ✅ |
| | 02 | [Testing](chapters/02_testing/README.md) | ✅ |
| | 03 | [APIs and services](chapters/03_apis_and_services/README.md) | ✅ |
| | 04 | [Git workflow](chapters/04_git_workflow/README.md) | ✅ |
| **B. Ship anything** | 05 | [CI with GitHub Actions](chapters/05_ci_github_actions/README.md) | ✅ |
| | 06 | [Docker](chapters/06_docker/README.md) | ✅ |
| | 07 | [Supply-chain security](chapters/07_supply_chain_security/README.md) | ✅ |
| | 08 | [Config and secrets](chapters/08_config_and_secrets/README.md) | ✅ |
| | 09 | [Kubernetes core](chapters/09_kubernetes_core/README.md) | ✅ |
| | 10 | [Kubernetes ops](chapters/10_kubernetes_ops/README.md) | ✅ |
| | 11 | [GitOps, Terraform and cloud](chapters/11_gitops_terraform_cloud/README.md) | ✅ |
| **C. Ship a model** | 12 | [Data and experiment tracking](chapters/12_data_and_experiment_tracking/README.md) | ✅ |
| | 13 | [Training pipelines](chapters/13_training_pipelines/README.md) | ✅ |
| | 14 | [Model registry and serving](chapters/14_model_registry_and_serving/README.md) | ✅ |
| | 15 | [Monitoring and retraining](chapters/15_monitoring_and_retraining/README.md) | ✅ |
| | 16 | [Online features](chapters/16_online_features/README.md) | ✅ |
| **D. Ship an LLM app** | 17 | [LLM service](chapters/17_llm_service/README.md) | ✅ |
| | 18 | [RAG](chapters/18_rag/README.md) | ✅ |
| | 19 | [Evals as a CI gate](chapters/19_evals_as_ci_gate/README.md) | ✅ |
| | 20 | [Guardrails and safety](chapters/20_guardrails_and_safety/README.md) | ✅ |
| | 21 | [LLM ops at scale](chapters/21_llm_ops_at_scale/README.md) | ✅ |
| **E. Operate in prod** | 22 | [Before-prod gates and releases](chapters/22_before_prod_gates_and_releases/README.md) | ✅ |
| | 23 | [After prod: observability](chapters/23_after_prod_observability/README.md) | ✅ |
| | 24 | [Incidents and resilience](chapters/24_incidents_and_resilience/README.md) | ✅ |
| | 25 | [Cost and compliance](chapters/25_cost_and_compliance/README.md) | ✅ |
| | ⭐ | [Capstone: commit to prod, with a market-hours deploy freeze](chapters/26_capstone/README.md) | ✅ |

## Quick start

You need Python 3.11+ and [uv](https://docs.astral.sh/uv/).

    $ git clone https://github.com/<your-username>/ship-to-prod.git
    $ cd ship-to-prod
    $ uv sync          # creates .venv and installs the dev tools
    $ uv run pytest    # runs the tests

The tests in `tests/` describe what the code must do. In chapter 01 you write the code that makes them pass.

## Credits

The chapter format is inspired by Aurélien Géron's [handson-ml3](https://github.com/ageron/handson-ml3) notebooks. All company names and trades here are made up.
