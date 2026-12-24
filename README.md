# IncidentZero Replay

Step through three recorded runs of an AI incident response agent.

The agent investigates simulated production incidents under a strict budget. The model proposes each step, and Python validates it, runs it and checks the result. In all three runs it stopped at its model call limit and escalated to a human with evidence, because no action had restored the system.

This repository holds the replay viewer and shortened run data only. The agent source and the simulator are not included, because they belong to a university assignment.

## Run it

```
pip install -r requirements.txt
streamlit run app.py
```

No API key is needed.
