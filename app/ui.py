"""Petits utilitaires d'affichage partagés par tous les onglets."""
import streamlit as st

from pathlib import Path


def inject_css():
    css = (Path(__file__).parent / "style.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def euro(x):
    return f"{x:,.0f}".replace(",", " ") + " €"


def section_head(eyebrow, titre, sous_titre):
    st.markdown(f'<div class="section-head"><div class="eyebrow">{eyebrow}</div><h2>{titre}</h2><p>{sous_titre}</p></div>',
                unsafe_allow_html=True)


def insight(html):
    st.markdown(f'<div class="insight">{html}</div>', unsafe_allow_html=True)


def plot(fig, height=None):
    fig.update_layout(
        template="plotly_white",
        colorway=["#171717","#D5B900","#8D7B3C","#8B8B8B","#C1A957"],
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#000000",
        margin=dict(l=20, r=18, t=58, b=22),
        legend_title_text="",
        title_font_color="#000000",
        xaxis=dict(color="#000000", tickfont=dict(color="#000000"), title_font=dict(color="#000000")),
        yaxis=dict(color="#000000", tickfont=dict(color="#000000"), title_font=dict(color="#000000")),
        legend=dict(font=dict(color="#000000"))
    )
    if height: fig.update_layout(height=height)
    st.plotly_chart(fig, width="stretch")
