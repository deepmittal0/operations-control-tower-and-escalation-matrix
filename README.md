# Order Delay Escalation Matrix

![Project illustration](assets/project-illustration.jpg)

## Problem and solution
Routes delayed orders to escalation owners using configurable, inclusive delay thresholds. JSON configuration overrides the synthetic default matrix.

```mermaid
flowchart LR
 A[Input] --> B[Validation]
 B --> C[Decision logic]
 C --> D[Result]
```

## Quick start
Python 3.11+; no third-party dependencies.

```bash
python escalation.py 6
python -m unittest discover -s tests
```

## Limitations and next steps
This is a local decision helper, not a live order control tower. Excel reports and SLA integrations remain future additions.
