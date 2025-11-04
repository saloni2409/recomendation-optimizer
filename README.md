# Optimization Techniques Implementation

This repository contains implementations of various optimization techniques commonly used in mathematical optimization and machine learning. Each technique is implemented in a separate Jupyter notebook with detailed explanations and examples.

## Repository Structure

```
optimization-techniques/
├── derivative_free_methods/
│   ├── dichotomous_search.ipynb
│   ├── fibonacci_search.ipynb
│   └── golden_section_search.ipynb
├── line_search/
│   ├── exact_line_search.ipynb
│   └── inexact_line_search.ipynb
├── numerical_methods/
│   ├── newton_method.ipynb
│   └── bfgs_method.ipynb
├── penalty_barrier_methods/
│   ├── barrier_method.ipynb
│   └── exact_penalty_method.ipynb
├── interior_point_methods/
│   ├── dual_ipm.ipynb
│   └── path_following_pd_ipm.ipynb
└── integer_programming/
    └── integer_programming.ipynb
```

## Techniques Overview

### 1. Derivative-free Methods
- **Dichotomous Search**: Implementation for single-variable unimodal functions
- **Fibonacci Search**: Optimization using Fibonacci sequence properties
- **Golden-section Search**: Implementation using golden ratio for optimal interval reduction

### 2. Line Search Methods
- **Exact Line Search**: Finds exact minimizer along search direction
- **Inexact Line Search**: Practical implementation with Wolfe conditions

### 3. Numerical Methods
- **Newton's Method**: Uses gradient and Hessian information
- **BFGS Method**: Quasi-Newton method with Hessian approximation

### 4. Penalty and Barrier Methods
- **Barrier Method**: Interior point approach using logarithmic barriers
- **Exact Penalty Method**: L1 penalty implementation for constraints

### 5. Interior Point Methods
- **Dual Interior Point Method**: Implementation focusing on dual form
- **Path-Following PD-IPM**: Primal-dual implementation with path following

### 6. Integer Programming
- Implementation for problems with integer constraints

## Usage

Each notebook follows a consistent structure:
1. Problem Definition
2. Mathematical Background
3. Implementation
4. Example Usage
5. Visualization
6. Performance Analysis

### Data Input Format
All implementations accept data in the following formats:
- NumPy arrays
- Pandas DataFrames
- CSV files
- Custom data structures (with proper documentation)

### Common Interface
Each implementation provides:
```python
class Optimizer:
    def __init__(self, **kwargs):
        # Initialize optimizer with specific parameters
        pass
        
    def fit(self, objective_function, constraints=None):
        # Optimize the objective function
        pass
        
    def predict(self, X):
        # Apply the optimization results to new data
        pass
```

## Requirements
- Python 3.8+
- NumPy
- Pandas
- SciPy
- Matplotlib
- Jupyter Notebook

## Installation
```bash
pip install -r requirements.txt
```

## Requirements & Running Tests

1. Create and activate a Python 3.8+ environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Quick smoke test (verifies required packages can be imported):

```bash
python -c "import numpy,pandas,matplotlib,scipy; print('imports OK')"
```

4. Running the notebooks' unit tests:

- Many notebooks include small unit tests inside `if __name__ == '__main__':` blocks. To run those tests you can execute the notebook with nbconvert (requires `jupyter`):

```bash
jupyter nbconvert --to notebook --execute path/to/notebook.ipynb --ExecutePreprocessor.timeout=600
```

- Alternatively, extract the test logic into standalone `tests/` scripts and run `pytest`.

Notes:
- If you don't have `jupyter` installed, installing the `requirements.txt` above will provide it.
- For reproducible runs, use the included `requirements.txt` to pin package versions.

## Contributing
Contributions are welcome! Please read the contributing guidelines before submitting pull requests.

## License
MIT License

## References
- [1397] Dichotomous and Fibonacci Search Methods
- [1442, 1443] Line Search Methods
- [1459, 1462] Newton's Method
- [1479, 1480] BFGS Method
- [1553, 1554] Barrier Methods
- [1592, 1593] Exact Penalty Methods
- [1623, 1624] Dual Interior Point Methods
- [1645] Path-Following Methods
- [1522] Integer Programming

## Project Summary / Tracking

An online summary and tracker for this project is available here:

https://docs.google.com/spreadsheets/d/1KoRvEzZNBKlGrbbz5BnxFKAkKGprH4693D0e-W9BJu0/edit?gid=0#gid=0

## Problem Statement

The formal problem statement used for this project is included in the repository:
The formal problem statement PDF is included at:

`docs/problem_statement.pdf`

Open that PDF to read the full problem description and objectives.

## Notes

The numerical methods examples live in Jupyter notebooks under
`src/numerical_methods/` (or `numerical_methods/` when the package is
installed). See the notebooks for runnable examples and visualization of
each method.