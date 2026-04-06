import streamlit as st
from prompts import (
    build_experiment_prompt,
    build_content_prompt,
    build_ops_prompt,
    build_summary_prompt,
)
from llm import ask_llm

st.set_page_config(page_title="AI Growth Ops Copilot", page_icon="🚀", layout="wide")

st.title("🚀 AI Growth Ops Copilot")
st.caption("Generate growth experiments, content variants, and KPI plans for freemium teams.")
st.info("This tool helps a freemium growth team go from a conversion problem to launch-ready experiment assets faster.")

with st.expander("Example use case"):
    st.markdown("""
**Scenario:**  
The growth team wants to improve conversion from active free users to paid users, but creating experiments and content variants manually takes too long.
""")

# -----------------------------
# Session state initialization
# -----------------------------
if "summary_output" not in st.session_state:
    st.session_state["summary_output"] = ""

if "experiments_output" not in st.session_state:
    st.session_state["experiments_output"] = ""

if "content_output" not in st.session_state:
    st.session_state["content_output"] = ""

if "ops_output" not in st.session_state:
    st.session_state["ops_output"] = ""

if "selected_experiment" not in st.session_state:
    st.session_state["selected_experiment"] = ""

# -----------------------------
# Reset button
# -----------------------------
if st.button("Reset All"):
    st.session_state["summary_output"] = ""
    st.session_state["experiments_output"] = ""
    st.session_state["content_output"] = ""
    st.session_state["ops_output"] = ""
    st.session_state["selected_experiment"] = ""
    st.rerun()

# -----------------------------
# Input form
# -----------------------------
st.subheader("1. Describe the growth problem")

with st.form("growth_input_form"):
    col1, col2 = st.columns(2)

    with col1:
        product = st.selectbox("Product", ["Avast", "AVG", "CCleaner"])
        channel = st.selectbox("Channel", ["Email", "In-App", "Email + In-App"])

    with col2:
        goal = st.text_input("Goal", value="Increase free-to-paid conversion")
        segment = st.text_input(
            "User segment",
            value="Active free users who have not upgraded after repeated use"
        )

    generate_clicked = st.form_submit_button("Generate Experiment Ideas")

# -----------------------------
# Generate summary + experiments
# -----------------------------
if generate_clicked:
    summary_prompt = build_summary_prompt(product, goal, segment)
    experiment_prompt = build_experiment_prompt(product, goal, segment, channel)

    with st.spinner("Generating summary and experiment ideas..."):
        st.session_state["summary_output"] = ask_llm(summary_prompt)
        st.session_state["experiments_output"] = ask_llm(experiment_prompt)
        st.session_state["content_output"] = ""
        st.session_state["ops_output"] = ""
        st.session_state["selected_experiment"] = ""

    st.rerun()

# -----------------------------
# Show summary
# -----------------------------
if st.session_state["summary_output"]:
    st.subheader("2. Executive Summary")
    st.markdown(st.session_state["summary_output"])

# -----------------------------
# Show experiments
# -----------------------------
if st.session_state["experiments_output"]:
    st.subheader("3. Experiment Ideas")
    st.markdown(st.session_state["experiments_output"])

    st.subheader("4. Select One Experiment")
    selected_experiment = st.text_area(
        "Selected experiment",
        height=250,
        placeholder="Paste the experiment you want to expand here",
        key="selected_experiment"
    )

    col_a, col_b = st.columns(2)

    with col_a:
        if st.button("Generate Content Variants"):
            if selected_experiment.strip():
                prompt = build_content_prompt(selected_experiment)
                with st.spinner("Generating content variants..."):
                    st.session_state["content_output"] = ask_llm(prompt)
            else:
                st.warning("Please paste one experiment first.")

    with col_b:
        if st.button("Generate Ops + KPI Plan"):
            if selected_experiment.strip():
                prompt = build_ops_prompt(selected_experiment)
                with st.spinner("Generating ops and KPI plan..."):
                    st.session_state["ops_output"] = ask_llm(prompt)
            else:
                st.warning("Please paste one experiment first.")

# -----------------------------
# Show content variants
# -----------------------------
if st.session_state["content_output"]:
    st.subheader("5. Content Variants")
    st.markdown(st.session_state["content_output"])

# -----------------------------
# Show ops plan
# -----------------------------
if st.session_state["ops_output"]:
    st.subheader("6. Ops + KPI Plan")
    st.markdown(st.session_state["ops_output"])

# -----------------------------
# Download report
# -----------------------------
if (
    st.session_state["summary_output"]
    or st.session_state["experiments_output"]
    or st.session_state["content_output"]
    or st.session_state["ops_output"]
):
    full_report = f"""
# AI Growth Ops Copilot Report

## Executive Summary
{st.session_state["summary_output"]}

## Experiment Ideas
{st.session_state["experiments_output"]}

## Content Variants
{st.session_state["content_output"]}

## Ops + KPI Plan
{st.session_state["ops_output"]}
"""

    st.download_button(
        label="Download Report",
        data=full_report,
        file_name="growth_ops_report.md",
        mime="text/markdown"
    )