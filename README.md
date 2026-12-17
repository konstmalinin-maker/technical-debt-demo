# Technical Debt Demo

[![Code Quality Gate](https://github.com/konstmalinin-maker/technical-debt-demo/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/konstmalinin-maker/technical-debt-demo/actions/workflows/quality.yml)

Учебная работа №16. История содержит исходную версию `v0-dirty` и рефакторинг `v1-clean`. Ветка `feature/bad-code` предназначена только для отрицательного контроля и не должна сливаться в main.

```bash
python -m pip install -r requirements.txt
pytest --cov=app --cov-report=term-missing --cov-fail-under=90
python scripts/quality_check.py
mutmut run --max-children 2
mutmut results
python scripts/mutation_gate.py
```

Local quality gate fails below 90% line coverage, below 9.5 Pylint points, above CC 5, on exact repeated long function bodies, or on mutation score ≤70%. These are independent from SonarQube metrics.

## SonarQube Cloud

[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=konstmalinin-maker_technical-debt-demo&metric=alert_status)](https://sonarcloud.io/dashboard?id=konstmalinin-maker_technical-debt-demo&branch=main)
[![Maintainability](https://sonarcloud.io/api/project_badges/measure?project=konstmalinin-maker_technical-debt-demo&metric=sqale_rating)](https://sonarcloud.io/dashboard?id=konstmalinin-maker_technical-debt-demo&branch=main)
[![Coverage](https://sonarcloud.io/api/project_badges/measure?project=konstmalinin-maker_technical-debt-demo&metric=coverage)](https://sonarcloud.io/dashboard?id=konstmalinin-maker_technical-debt-demo&branch=main)

SonarQube Cloud checks its built-in gate. Cloud passed both `main` and the small negative-control PR; it does not demonstrate the custom gate. A standalone SonarQube Community Build rejected the negative control (90.5% overall coverage against a local 95% gate). Do not merge `feature/bad-code`.

[Ten real measured revisions](docs/sonar/metrics_history.csv) contain nine main-line snapshots and the separately labeled negative branch. The [Measured SonarQube Replay workflow](https://github.com/konstmalinin-maker/technical-debt-demo/actions/workflows/sonar-replay.yml) generates the plot and provides the CSV and PNG as an artifact. The Cloud job collects its separate, actual main-branch history.


In a standalone local SonarQube installation use the same source properties and the scanner CLI for the two snapshots. Generate and supply coverage.xml on `v1-clean`; the baseline has no tests.
