# Backend test conventions

## Run

From the repository root (with the project venv active):

```bash
python -m pytest
```

`pytest.ini` at the root sets `testpaths = backend/tests` and `pythonpath = backend`, so `app.*` imports
resolve. The older form, `cd backend && python -m pytest tests -q`, still works.

## Conventions

- **Synthetic data only.** No real student data, names or exports (RULES.md #9). Prefer the provisional
  IDs already used in the docs (`P1`–`T4`, `MEC-*`, `ITM-*`) so fixtures read like real content.
- **Files:** `test_<module>.py`; one behaviour per test, named `test_<behaviour>`.
- **Shared builders live in `conftest.py`** as factory fixtures (prototype: `make_question`, `make_bank`,
  `make_attempts`; curriculum: `make_node`, `make_edge`, `make_curriculum`;
  items: `make_option`, `make_rationale`, `make_item`). Add a factory there when two or more test modules need the same object; keep
  one-off setup inside the test.
- **Unit tests stay pure:** no network, database, clock or filesystem dependence.
- **Markers are strict** (`--strict-markers`): register any new marker in `pytest.ini` before using it.
- **Expected failures are strict** (`xfail_strict = true`): an `xfail` that starts passing fails the run.
- Report only tests actually run and their exact outcome (RULES.md #11).

## Not yet available

Database fixtures, test-database configuration and DB factories wait for `feat/database-infrastructure`
(Zeem): engine/session factory, declarative `Base`, DB settings and Alembic. API/TestClient fixtures wait
for `feat/backend-foundation`. Do not add stand-ins for either.
