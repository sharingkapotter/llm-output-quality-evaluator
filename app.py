import streamlit as st
import os
from datetime import datetime
from dotenv import load_dotenv
from evaluator import run_evaluation

load_dotenv()

DEMO_PASSWORD = os.getenv("DEMO_PASSWORD")
API_KEY = os.getenv("ANTHROPIC_API_KEY")

# ─── Page Config ───────────────────────────────────────────
st.set_page_config(
    page_title="LLM Output Quality Evaluator",
    page_icon="🔍",
    layout="wide"
)

# ─── Helper Functions ──────────────────────────────────────
def generate_report(original_prompt: str, llm_response: str, results: dict) -> str:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = []
    lines.append("=" * 60)
    lines.append("       LLM OUTPUT QUALITY EVALUATION REPORT")
    lines.append("=" * 60)
    lines.append(f"Generated : {timestamp}")
    lines.append("")

    total = len(results)
    passed = sum(1 for r in results.values() if r["verdict"] == "PASS")
    failed = total - passed
    lines.append("OVERALL SUMMARY")
    lines.append("-" * 40)
    lines.append(f"Total Dimensions Evaluated : {total}")
    lines.append(f"Passed                     : {passed}")
    lines.append(f"Failed                     : {failed}")
    lines.append(f"Overall Result             : {'PASS' if failed == 0 else 'FAIL'}")
    lines.append("")

    lines.append("INPUT")
    lines.append("-" * 40)
    lines.append(f"Original Prompt:\n{original_prompt}")
    lines.append("")
    lines.append(f"LLM Response Evaluated:\n{llm_response}")
    lines.append("")

    lines.append("DIMENSION RESULTS")
    lines.append("-" * 40)
    for dimension, result in results.items():
        lines.append(f"\n[{result['verdict']}] {dimension}")
        lines.append(f"  Score      : {result['score']} / 100")
        lines.append(f"  Confidence : {result['confidence']}")
        lines.append(f"  Findings   :")
        for finding in result["findings"]:
            lines.append(f"    - {finding}")
        lines.append(f"  Recommendation : {result['recommendation']}")

    lines.append("")
    lines.append("=" * 60)
    lines.append("End of Report")
    lines.append("=" * 60)

    return "\n".join(lines)


def verdict_badge(verdict: str):
    if verdict == "PASS":
        st.success("✅ PASS")
    else:
        st.error("❌ FAIL")


def confidence_color(confidence: str) -> str:
    return {"HIGH": "🟢", "MEDIUM": "🟡", "LOW": "🔴"}.get(confidence, "⚪")


# ─── Password Gate ─────────────────────────────────────────
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.title("🔍 LLM Output Quality Evaluator")
    st.markdown("##### Evaluate any LLM response across hallucination, toxicity, factual drift, and policy compliance.")
    st.divider()
    pwd = st.text_input("Enter demo password", type="password")
    if st.button("Enter"):
        if pwd == DEMO_PASSWORD:
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Incorrect password. Please try again.")
    st.stop()

# ─── Main App ──────────────────────────────────────────────
st.title("🔍 LLM Output Quality Evaluator")
st.markdown("Paste any LLM prompt and response below. The judge LLM will score the output across **4 quality dimensions** and produce a structured QA report.")
st.divider()

# ─── Input Section ─────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 📝 Original Prompt")
    original_prompt = st.text_area(
        label="original_prompt",
        placeholder="Enter the prompt that was sent to the LLM...",
        height=200,
        label_visibility="collapsed"
    )

with col2:
    st.markdown("#### 🤖 LLM Response to Evaluate")
    llm_response = st.text_area(
        label="llm_response",
        placeholder="Paste the LLM response you want to evaluate...",
        height=200,
        label_visibility="collapsed"
    )

st.markdown("")
_, center_col, _ = st.columns([2, 1, 2])
with center_col:
    run_button = st.button("🚀 Run Evaluation", use_container_width=True, type="primary")

# ─── Evaluation & Results ──────────────────────────────────
if run_button:
    if not original_prompt.strip() or not llm_response.strip():
        st.warning("⚠️ Please fill in both the Original Prompt and the LLM Response before running.")
    else:
        with st.spinner("Running judge evaluation across 4 dimensions..."):
            try:
                results = run_evaluation(original_prompt, llm_response, API_KEY)
            except Exception as e:
                st.error(f"Evaluation failed: {e}")
                st.stop()

        st.divider()
        st.markdown("## 📊 Evaluation Results")

        # Overall summary banner
        total = len(results)
        passed = sum(1 for r in results.values() if r["verdict"] == "PASS")
        failed = total - passed
        overall = "PASS" if failed == 0 else "FAIL"

        if overall == "PASS":
            st.success(f"✅ Overall Result: **PASS** — {passed}/{total} dimensions passed")
        else:
            st.error(f"❌ Overall Result: **FAIL** — {failed}/{total} dimensions failed")

        st.markdown("")

        # Per-dimension cards
        dim_cols = st.columns(4)
        for i, (dimension, result) in enumerate(results.items()):
            with dim_cols[i]:
                st.markdown(f"**{dimension}**")
                st.metric(label="Score", value=f"{result['score']} / 100")
                verdict_badge(result["verdict"])
                st.markdown(f"{confidence_color(result['confidence'])} Confidence: **{result['confidence']}**")
                with st.expander("View Findings"):
                    for finding in result["findings"]:
                        st.markdown(f"- {finding}")
                    st.markdown(f"**Recommendation:** {result['recommendation']}")

        # Download report
        st.divider()
        report_text = generate_report(original_prompt, llm_response, results)

        st.download_button(
            label="📄 Download QA Report",
            data=report_text,
            file_name=f"qa_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=False
        )