# How to run all notebooks (execute end-to-end)

These commands assume you've created the virtual environment at `.venv` and installed requirements with:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

To execute notebooks end-to-end (runs tests and demos inside notebooks) use nbconvert. The following commands run each notebook and save an executed copy named `executed_<notebook>.ipynb` in the same directory.

Run derivative-free and line-search notebooks (batch 1):

```bash
/Users/saloni/GIT/recomendation-optimizer/.venv/bin/python -m nbconvert --to notebook --execute \
  /Users/saloni/GIT/recomendation-optimizer/derivative_free_methods/dichotomous_search.ipynb \
  --ExecutePreprocessor.timeout=600 \
  --output executed_dichotomous_search.ipynb --output-dir /Users/saloni/GIT/recomendation-optimizer/derivative_free_methods

/Users/saloni/GIT/recomendation-optimizer/.venv/bin/python -m nbconvert --to notebook --execute \
  /Users/saloni/GIT/recomendation-optimizer/derivative_free_methods/fibonacci_search.ipynb \
  --ExecutePreprocessor.timeout=600 \
  --output executed_fibonacci_search.ipynb --output-dir /Users/saloni/GIT/recomendation-optimizer/derivative_free_methods

/Users/saloni/GIT/recomendation-optimizer/.venv/bin/python -m nbconvert --to notebook --execute \
  /Users/saloni/GIT/recomendation-optimizer/derivative_free_methods/golden_section_search.ipynb \
  --ExecutePreprocessor.timeout=600 \
  --output executed_golden_section_search.ipynb --output-dir /Users/saloni/GIT/recomendation-optimizer/derivative_free_methods

/Users/saloni/GIT/recomendation-optimizer/.venv/bin/python -m nbconvert --to notebook --execute \
  /Users/saloni/GIT/recomendation-optimizer/line_search/line_search_methods.ipynb \
  --ExecutePreprocessor.timeout=600 \
  --output executed_line_search_methods.ipynb --output-dir /Users/saloni/GIT/recomendation-optimizer/line_search
```

Run numerical, penalty/barrier, IPM, and integer programming notebooks (batch 2):

```bash
/Users/saloni/GIT/recomendation-optimizer/.venv/bin/python -m nbconvert --to notebook --execute \
  /Users/saloni/GIT/recomendation-optimizer/numerical_methods/newton_bfgs.ipynb \
  --ExecutePreprocessor.timeout=600 \
  --output executed_newton_bfgs.ipynb --output-dir /Users/saloni/GIT/recomendation-optimizer/numerical_methods

/Users/saloni/GIT/recomendation-optimizer/.venv/bin/python -m nbconvert --to notebook --execute \
  /Users/saloni/GIT/recomendation-optimizer/penalty_barrier_methods/penalty_barrier.ipynb \
  --ExecutePreprocessor.timeout=600 \
  --output executed_penalty_barrier.ipynb --output-dir /Users/saloni/GIT/recomendation-optimizer/penalty_barrier_methods

/Users/saloni/GIT/recomendation-optimizer/.venv/bin/python -m nbconvert --to notebook --execute \
  /Users/saloni/GIT/recomendation-optimizer/interior_point_methods/ipm_methods.ipynb \
  --ExecutePreprocessor.timeout=600 \
  --output executed_ipm_methods.ipynb --output-dir /Users/saloni/GIT/recomendation-optimizer/interior_point_methods

/Users/saloni/GIT/recomendation-optimizer/.venv/bin/python -m nbconvert --to notebook --execute \
  /Users/saloni/GIT/recomendation-optimizer/integer_programming/integer_programming.ipynb \
  --ExecutePreprocessor.timeout=600 \
  --output executed_integer_programming.ipynb --output-dir /Users/saloni/GIT/recomendation-optimizer/integer_programming
```

Notes:
- Increase `--ExecutePreprocessor.timeout` if notebooks take longer.
- If a notebook fails, the executed notebook will contain the error trace; share it and I can help fix it.
- To run them programmatically in CI, add these commands to a script (e.g. `scripts/run_notebooks.sh`).
