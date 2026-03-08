# Diagrama de estados (FSM)

```mermaid
stateDiagram-v2
    [*] --> received
    received --> analyzing : start_analysis
    analyzing --> pending_docs : missing_docs
    analyzing --> approved : approved
    analyzing --> rejected : rejected
    pending_docs --> analyzing : docs_received
    pending_docs --> rejected : rejected
    approved --> finalized : final_steps
```
