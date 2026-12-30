"""Validate the rendered FAIR example and execute it in a fresh kernel."""

import math
import re
from pathlib import Path

import nbformat
from nbclient import NotebookClient


def validate_example(notebook, description):
    outputs = [
        output
        for cell in notebook.cells
        if cell.cell_type == "code"
        for output in cell.outputs
    ]
    assert not any(output.output_type == "error" for output in outputs), description
    assert any(output.get("data", {}).get("image/png") for output in outputs), (
        f"{description}: missing distribution plot"
    )

    stdout = "".join(
        output.text
        for output in outputs
        if output.output_type == "stream" and output.name == "stdout"
    )
    probable = re.search(r"^Probable Risk: Low \$([\d,]+)$", stdout, re.MULTILINE)
    worst_case = re.search(
        r"^Worst Case Risk: Moderate \$([\d,]+)$", stdout, re.MULTILINE
    )
    assert probable and worst_case, f"{description}: unexpected risk ratings"

    probable_loss = int(probable.group(1).replace(",", ""))
    worst_case_loss = int(worst_case.group(1).replace(",", ""))

    # Identical threat and control distributions imply about 50% vulnerability.
    # Allow for sampling variation and numerical library updates.
    assert math.isclose(probable_loss, 12_500, rel_tol=0.02), description
    assert math.isclose(worst_case_loss, 125_000, rel_tol=0.02), description
    # The two loss inputs differ by a factor of ten. Allow for dollar rounding.
    assert abs(worst_case_loss - 10 * probable_loss) <= 6, description

    print(f"{description}: {probable.group(0)}, {worst_case.group(0)}")


def main():
    path = Path("RiskStudy.ipynb").resolve()
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    validate_example(notebook, "Saved example")

    # Execute in memory so CI never rewrites the committed notebook.
    NotebookClient(
        notebook,
        kernel_name="python3",
        timeout=120,
        resources={"metadata": {"path": str(path.parent)}},
    ).execute()

    nbformat.validate(notebook)
    validate_example(notebook, "Fresh execution")


if __name__ == "__main__":
    main()
