# Contributing to StayPriceAI

Thanks for your interest in improving StayPriceAI! This is a small solo-maintained
project, so contributions of any size are welcome — bug fixes, docs, tests, or new
features.

## Getting started

1. Fork the repo and clone your fork.
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements-dev.txt
   ```
3. Create a branch for your change:
   ```bash
   git checkout -b fix/short-description
   ```

## Making changes

- Keep pull requests focused on a single change where possible.
- Run the test suite before opening a PR:
  ```bash
  pytest
  ```
- Run the linter and formatter:
  ```bash
  flake8 src app.py --max-line-length=120 --extend-ignore=E203,W503
  black src app.py tests --line-length 120
  ```
- Add or update tests for any behavior change.

## Submitting a pull request

1. Push your branch and open a PR against `main`.
2. Describe what changed and why in the PR description.
3. Link any related issue.
4. Make sure CI is green before requesting review.

## Reporting bugs

Please open an issue using the Bug Report template and include:
- Steps to reproduce
- Expected vs. actual behavior
- Python version and OS

## Code of Conduct

By participating in this project, you agree to abide by the
[Code of Conduct](CODE_OF_CONDUCT.md).
