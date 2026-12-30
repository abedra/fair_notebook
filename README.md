# FAIR Notebook

This project provides a simple notebook for performing risk assessments using
the [FAIR Framework](https://www.fairinstitute.org/what-is-fair).

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then
run the following commands from the project directory:

```bash
uv sync --locked
uv run --locked jupyter lab --port 9999
```

Open `RiskStudy.ipynb` in JupyterLab. The notebook includes the rendered
example using the original study's inputs. Select **Run > Run All Cells**
to execute the analysis from start to finish.

## Creating a New Study

Run the study creation script from the project directory and follow the prompt:

```bash
./create_study.sh
```

This copies the template into a new directory under `studies/`. Open the
copy in JupyterLab, replace the title, and fill in the assessment as described
below.

## Fill in the Notebook

Define the assets, threat community, and controls. Provide as much detail
and rationale as possible for the estimates, so that you can revisit the
study at a later date. Review the loss tolerance values to ensure that they
accurately reflect your organization.

Run the cells in order after changing the inputs. The notebook uses beta-PERT
sampling to estimate vulnerability from the fraction of samples where threat
capability exceeds control strength. It multiplies vulnerability by annual
threat event frequency to estimate loss event frequency, then multiplies that
frequency by the probable and worst-case losses to estimate annualized losses.
The final results qualify those losses against the loss tolerance thresholds.

The example uses a fixed random seed for reproducibility. Its results will
vary slightly from the original R notebook because Python uses a different
random number generator. When your study is complete, document any applicable
risk treatments.

## Docker

Alternatively, build and run the notebook using Docker:

```bash
docker build -t fair-notebook .
docker run --rm -it -p 127.0.0.1:9999:9999 fair-notebook
```

Open the Jupyter URL printed in the container logs. To persist your studies,
mount a local directory at `/work/studies` when running the container.
