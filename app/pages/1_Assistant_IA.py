
"""Page Assistant IA — Sales Intelligence 360°."""

from pathlib import Path
import runpy
import streamlit as st

st.set_page_config(
    page_title="Assistant IA | Sales Intelligence 360°",
    page_icon="🤖",
    layout="wide",
)

st.set_option("client.showSidebarNavigation", False)

if st.button("← Retour au dashboard"):
    st.switch_page("app.py")

assistant_path = (
    Path(__file__).resolve().parents[1]
    / "llm"
    / "assistant.py"
)

runpy.run_path(str(assistant_path), run_name="__main__")
