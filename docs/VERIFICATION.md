# Verification record

Date: 2026-10-17. Environment: Windows, Python 3.10.9; isolated environment with access to installed scientific packages.

From the repository root:

```bash
python -B docs/verify_offline.py
```

Captured output: [results.txt](results.txt).

XML and saved PBIX structure verified only. No disposable SQL Server/SSAS environment or Power BI GUI session was available; report metrics were not recomputed.

The check script is included so the scope is inspectable. No credentials, paid services or personal enrollment records were used.
