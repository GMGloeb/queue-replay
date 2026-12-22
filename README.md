# Conserving Trade Volume in Counterfactual Queue Replay

How many orders can a single trade fill? A simulator that evaluates each order independently can spend the same print several times. A shared volume budget fixes that error. A second accounting rule prevents displayed queue depth from being charged twice.

[Read the paper](main.pdf) · [Inspect the experiment](check.py)

Run `python3 check.py` with Python 3.10 or later. Build the manuscript with `tectonic main.tex`. All examples use constructed inputs.
