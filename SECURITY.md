# Security Policy

## Supported Versions

This project is actively maintained on the `main` branch only. There are no
older maintained release branches at this time.

| Version | Supported          |
| ------- | ------------------ |
| main    | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability in StayPriceAI, please **do not**
open a public GitHub issue.

Instead, report it privately by opening a
[GitHub Security Advisory](https://github.com/Siddharth07777/StayPriceAI/security/advisories/new)
for this repository, or by contacting the maintainer directly through GitHub.

Please include:
- A description of the vulnerability and its potential impact
- Steps to reproduce it
- Any suggested fix, if you have one

You can expect an initial response within 5 business days. Confirmed
vulnerabilities will be patched and disclosed responsibly once a fix is
available.

## Scope

Known areas of interest for security review:
- Flask input handling in `app.py` (`/`, `/predict_api`)
- Deserialization of trained model artifacts (`Artifacts/*.pkl`) via `pickle`
- Dependency vulnerabilities in `requirements.txt`

`debug` mode must never be enabled in a production deployment — it is
controlled via the `FLASK_DEBUG` environment variable and defaults to `false`.
