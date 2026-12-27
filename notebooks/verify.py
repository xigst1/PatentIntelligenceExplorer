"""Execute the audit in memory, keeping local output out of Git."""
from pathlib import Path

import nbformat
from nbclient import NotebookClient

path = Path(__file__).with_name("01_exploration.ipynb")
book = nbformat.read(path, as_version=4)
NotebookClient(book, timeout=60).execute()
for cell in book.cells:
    for output in cell.get("outputs", []):
        if output.output_type == "stream":
            print(output.text, end="")
