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

After enabling CI-based analysis in the Sonar project, configure GitHub repository variables `SONAR_PROJECT_KEY` and `SONAR_ORGANIZATION`, and the repository secret `SONAR_TOKEN`. Do not commit the token. Set the project gate to cover new-code coverage ≥80%, duplicated lines ≤3%, no Major-or-higher new findings, and maintainability A using the project's supported issue/rating modes. In branch protection require `quality`; once the Sonar job runs successfully, require its own `SonarQube Gate` check as well. A disabled/skipped Sonar job is not a successful analysis.

The optional Sonar job uses the actual scanner and waits for the real gate. It retrieves debt in minutes, coverage and duplicate density using the Sonar API on main. The last ten available analyses are plotted and uploaded as a GitHub Actions artifact; if fewer ran, only those actually available appear. Do not mix local trend values with server data. Badge templates after project setup:

- `https://sonarcloud.io/api/project_badges/measure?project=PROJECT_KEY&metric=alert_status`
- `https://sonarcloud.io/api/project_badges/measure?project=PROJECT_KEY&metric=sqale_rating`
- `https://sonarcloud.io/api/project_badges/measure?project=PROJECT_KEY&metric=coverage`

In a standalone local SonarQube installation use the same source properties and the scanner CLI for the two snapshots. Generate and supply coverage.xml on `v1-clean`; the baseline has no tests.
