# FAIR Notebook agent guidelines

## Project context

- This repository provides a small, reproducible Jupyter notebook for performing
  Factor Analysis of Information Risk (FAIR) assessments.
- `RiskStudy.ipynb` is the primary deliverable and the reference example. Its
  filename is linked from an existing blog post. Preserve that path, the study
  workflow, and the rendered example unless the requested change requires otherwise.
- `pyproject.toml` and `uv.lock` define the Python environment. The project uses
  Python 3.11 or newer, NumPy, Matplotlib, and JupyterLab.
- `create_study.sh` copies the template into a new directory under `studies/`.
  `Dockerfile` provides an alternative way to run the notebook.
- Keep the project small and approachable for someone following the example.
  Prefer straightforward notebook cells and existing dependencies.

## Development workflow

- Read the relevant notebook cells and their rendered outputs before changing the
  analysis. Use the existing example and README as the starting point.
- Manage Python dependencies with uv. Use `uv add` or `uv remove` for dependency
  changes and keep `pyproject.toml` and the generated `uv.lock` consistent.
- Keep changes focused on the requested task. Use descriptive snake_case names,
  clear Python, and vectorized NumPy operations where appropriate. Explain the
  reasoning behind non-obvious calculations in adjacent Markdown cells.
- Preserve existing study inputs, cell order and user-editable estimates when
  evolving the template. Keep setup, Docker and README instructions consistent.
- Treat individual studies as user data. Avoid modifying existing copies,
  overwriting studies, or adding real assessment data, credentials, local
  environments, caches or checkpoints to commits.

## Risk calculation conventions

- The example uses 100,000 independent beta-PERT samples of threat capability
  and control strength on a 0–100 scale. The confidence input is the PERT shape
  weight. Keep the reproducible random seed and aligned sample arrays.
- Vulnerability is the fraction of samples where threat capability exceeds
  control strength. Annual loss event frequency is vulnerability multiplied by
  annual threat event frequency. Annualized loss is loss event frequency
  multiplied by per-event loss magnitude.
- Preserve consistent units (annual frequency, per-event currency amounts,
  decimal probabilities) and validate estimate bounds and special cases.
- The original study uses fixed probable and worst-case loss amounts. Retain
  the method and qualitative risk thresholds for compatibility unless a
  methodology change is requested. The legacy Low rating starts at
  `loss_very_low`. The `loss_low` value is a reference.
- With the existing example and locked dependencies, the rendered results are
  Low ($12,537) for probable risk and Moderate ($125,368) for worst-case risk.
  Small sampling differences may occur if the numerical dependencies change.
- Explain model assumptions and deliberate changes to the risk methodology.
  Use publicly accessible, authoritative FAIR references and identify historical
  ISO/IEC 27005 material as such. Distinguish the six FAIR forms of loss from
  primary and secondary loss based on the scenario.

## Verification

Install the locked environment and launch the notebook with:

```bash
uv sync --locked
uv run --locked jupyter lab --port 9999
```

CI validates the saved example, executes it in a fresh kernel across supported
Python versions, checks study creation, and builds and validates the Docker image.
Run the same notebook check locally without rewriting the notebook:

```bash
uv run --locked python tests/validate_notebook.py
```

For changes to executable notebook cells or numerical dependencies, execute the
entire notebook in a fresh kernel and save the actual generated outputs:

```bash
uv run --locked jupyter nbconvert --to notebook --execute --inplace RiskStudy.ipynb
```

- Inspect the plots, risk ratings, annualized loss values and execution errors.
  Keep the notebook valid and renderable on GitHub. Use `nbformat` or structured
  JSON for programmatic edits and preserve unrelated cell metadata and outputs.
- Markdown-only edits can preserve existing outputs. Validate the notebook
  structure and confirm the rendered results are intact.
- Check risk-rating boundaries and relevant edge cases when changing calculations.
  Use focused checks suited to the change.
- When changing the study script, run `bash -n create_study.sh` and test it in an
  isolated directory, including a study name with spaces and duplicate names.
- For Docker or dependency changes, verify the container build and execute the
  notebook inside it when Docker is available.

```bash
docker build -t fair-notebook .
docker run --rm fair-notebook uv run --locked jupyter nbconvert --to notebook --execute --output /tmp/RiskStudy.ipynb RiskStudy.ipynb
```

- Review `git diff --check` and the relevant diff before completing changes.
  Report verification results and any limitations. Commit or push only when
  requested.

## Maintaining agent instructions

This file is the shared repository guidance. Keep tool-specific instruction
files focused on loading or referring to these guidelines so that assistants
receive consistent instructions.
