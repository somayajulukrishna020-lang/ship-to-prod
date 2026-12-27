Prod-readiness checklist
========================

Run through this before, during and after every release. Each item names the chapter that teaches it. Adapt it to your team. A checklist nobody updates is worse than none.

# Before prod

## Code and tests
1. Lint, format and type checks pass (ruff, mypy). *(01)*
2. Unit and integration tests pass, and coverage hasn't dropped. *(02)*
3. Money uses `Decimal`, never `float`. *(01)*
4. The change is reviewed in a pull request, and the commit says *why*. *(04)*

## Build and security
5. CI is green on the exact commit being shipped. *(05)*
6. The image is built once and promoted. It's never rebuilt per environment. *(06)*
7. No secrets in code, logs or images. The secret scan is clean. *(07, 08)*
8. Dependencies and the image have no critical vulnerabilities. *(07)*

## Data and models
9. Database migrations are backward compatible (expand, then contract) and rehearsed on a copy of prod. *(22)*
10. The model in the registry matches the one that passed evaluation. *(14)*
11. The new model has run in **shadow mode** on real traffic, with no user impact. *(14)*
12. The LLM eval suite passes: groundedness, hallucination rate, refusals. *(19)*
13. Guardrails were tested against prompt injection and PII leaks. *(20)*

## Environment
14. Staging mirrors prod: same image, same config shape, realistic data. *(08, 22)*
15. Dry runs are clean: `terraform plan`, `helm --dry-run`. *(10, 11)*
16. The load test hits the expected peak, plus headroom, within the latency budget. *(22)*
17. Health probes, resource limits and autoscaling are set. *(09, 10)*
18. The rollback plan is written down and was tested in staging. *(22)*
19. The release is outside the freeze window (no deploys 09:15 to 15:30 IST on trading days). *(capstone)*

# During the push

20. Feature flags are off by default for risky paths. *(22)*
21. Canary at 5%, then 25%, then 100%, with a watch period at each step. *(22)*
22. Automatic rollback triggers are set (error rate, latency, SLO burn). *(22, 23)*
23. Someone owns the release and is watching dashboards until it's done. *(23)*

# After prod

24. Smoke tests pass against prod within the first minutes. *(23)*
25. Error rate, latency (p50, p95, p99) and saturation are normal on dashboards. *(23)*
26. The SLO error budget isn't burning faster than planned. *(23)*
27. Model drift and data quality are inside thresholds. *(15)*
28. LLM answer quality, cost per request and tokens per user are tracked. *(17, 21)*
29. A/B or champion vs challenger results are reviewed before full rollout. *(15)*
30. Audit logs are written for regulated actions. *(25)*
31. Any incident gets a blameless postmortem with owners and dates. *(24)*
32. Backups ran, and a restore drill passed this quarter. *(24)*
