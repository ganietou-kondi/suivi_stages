# AGENTS.md

## Project

Django 5.2 internship-tracking app (`suivi_stages` project, single app `stages`). School/TP coursework — the root `*.md` files (`entreprise.md`, `requetes.md`, `mesure.md`, `tp_2_models.md`) are exercise answers, not documentation.

**Everything is in French**: model names, fields, views, templates, URL names, test function names. Keep all new code, identifiers, and tests in French to match.

## Tooling

- Managed with `uv` (Python 3.14 pinned in `.python-version`). Use `uv add`/`uv sync`, never `pip install`.
- No linter, formatter, typecheck, or CI is configured. Don't invent a verification order.

## Commands

```sh
uv run pytest                                   # all tests (config lives in pyproject.toml)
uv run pytest tests/test_entreprise.py          # a single file
uv run pytest -k nom_du_test                    # a single test by name
uv run python manage.py runserver
uv run python manage.py makemigrations stages
uv run python manage.py migrate
```

- pytest config is in `pyproject.toml`: `testpaths = ["tests"]`, `DJANGO_SETTINGS_MODULE = "suivi_stages.settings"`. Only `tests/` is collected — `stages/tests.py` is an empty stub; new tests go in `tests/` as plain functions using the `db` fixture.
- The committed `db.sqlite3` is local-only (gitignored). Tests use their own test database.

## Structure and conventions

- **One model per file** in `stages/models/`, re-exported in `stages/models/__init__.py`. Django identifies models only by the re-exported path (`stages.models.Entreprise`); moving a file without updating `__init__.py` breaks imports silently.
- Views follow the same pattern: package `stages/views/`, one file per subject (`entreprise.py`, `offre.py`), re-exported in `views/__init__.py`.
- `app_name = "stages"` — templates must use namespaced URLs: `{% url 'stages:liste_offres' %}`.
- Multi-table inheritance from `Personne` for `Etudiant`, `EnseignantReferent`, `TuteurEntreprise`.

## Gotchas

- `peuplement.py` (root) is a seed script with **stale imports**: it imports `Enseignant_referent`/`Tuteur_entreprise` but the classes were renamed to `EnseignantReferent`/`TuteurEntreprise`. Fix the names before running via `uv run python manage.py shell < peuplement.py`.
- Root `main.py` is an unused `uv` scaffold leftover.
- Query-count efficiency is part of the coursework: list views are expected to use `select_related`/`prefetch_related` (N+1 counts are measured and documented in `mesure.md`). Follow that pattern in any new list view.
