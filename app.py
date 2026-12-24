import json
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="IncidentZero Replay", page_icon="🚨", layout="wide")
ICONS = {"Plan": "🧭", "Replan": "🔁", "Observe": "🔍", "Act": "🔧", "Check": "❌", "End": "🙋"}
RUNS = json.loads(Path(__file__).with_name("runs.json").read_text(encoding="utf-8"))

st.title("🚨 IncidentZero Replay")
st.markdown("An AI agent investigates simulated production incidents. **The model proposes, Python decides.** Step through three recorded runs to see what it checked, what it tried and why it stopped.")

pick = st.radio("Choose an incident", list(RUNS), format_func=lambda k: RUNS[k]["title"])
run = RUNS[pick]
steps = run["steps"]
if st.session_state.get("run") != pick:
    st.session_state.run, st.session_state.pos = pick, 1

kinds = [s[0] for s in steps]
cols = st.columns(5)
cols[0].metric("Severity", run["severity"])
cols[1].metric("Outcome", "Escalated")
cols[2].metric("Fixes tried", kinds.count("Act"))
cols[3].metric("Failed recovery checks", kinds.count("Check"))
cols[4].metric("Plan revisions", kinds.count("Replan"))


def move(d):
    st.session_state.pos = max(1, min(len(steps), st.session_state.pos + d))


st.subheader("Replay")
nav = st.columns([1, 1, 4])
nav[0].button("Back", on_click=move, args=(-1,), width="stretch", disabled=st.session_state.pos == 1)
nav[1].button("Next", on_click=move, args=(1,), width="stretch", type="primary", disabled=st.session_state.pos == len(steps))
nav[2].slider("Step", 1, len(steps), key="pos")

kind, title, text = steps[st.session_state.pos - 1]
with st.container(border=True):
    st.caption(f"Step {st.session_state.pos} of {len(steps)} · {kind}")
    st.markdown(f"### {ICONS[kind]} {title}")
    if text:
        st.write(text)

with st.expander("All steps in this run"):
    st.dataframe([{"Step": i, "Type": k, "What happened": t, "Detail": d} for i, (k, t, d) in enumerate(steps, 1)], hide_index=True, width="stretch")

st.subheader("What the three runs show")
st.markdown("""
- **All three incidents ended in escalation.** The agent found no working fix within 14 model calls.
- **It never claimed success.** It checked recovery after every fix, and every check failed.
- **It handed over evidence.** Each run ended by passing its findings to a human.
- **High risk actions need a person.** Rollback, traffic shift and database failover require approval. None were requested in these runs.
""")
st.caption("Recorded with openai/gpt-oss-20b on Groq. Long texts are shortened and nothing runs live. The incident simulator was provided by a university course on Agentic AI. Agent by Hifza Umer, built with an AI coding assistant.")
