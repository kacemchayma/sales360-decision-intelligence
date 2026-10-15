"""Onglet 01 : performance, secteurs clients, remises, Pareto."""
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from ui import euro, plot


def render(ctx):
    s = ctx.s
    st.markdown('<div class="section-head"><div class="eyebrow">01 / DESCRIPTIVE INTELLIGENCE</div><h2>Le pouls de votre activité</h2><p>Comprendre les performances, la dynamique commerciale et les clients.</p></div>',unsafe_allow_html=True)
    a,b,c,d = st.columns(4)
    a.metric("Montant net observé", euro(s["montant_net_observe"].sum()))
    b.metric("Lignes de vente", f"{len(s):,}".replace(","," "))
    c.metric("Articles actifs", f"{s.article.nunique():,}".replace(","," "))
    d.metric("Secteurs clients", s["client"].nunique())
    daily = s.groupby("date", as_index=False)["montant_net_observe"].sum()
    left,right = st.columns([1.7,1])
    with left:
        plot(px.area(daily, x="date", y="montant_net_observe", markers=True, title="Évolution du montant net observé", labels={"montant_net_observe":"Montant net (€)","date":"Date"}), 370)
    with right:
        cust = s.groupby("client",as_index=False)["montant_net_observe"].sum().sort_values("montant_net_observe",ascending=False).head(10)
        plot(px.bar(cust, x="montant_net_observe", y="client", orientation="h", title="Top secteurs clients",labels={"montant_net_observe":"Montant (€)","client":"Client"}),370)
    cl, cr = st.columns(2)
    with cl:
        by_discount = s.groupby("remise",as_index=False).agg(volume=("qte","sum"), lignes=("article","size"))
        plot(px.bar(by_discount, x="remise", y="volume", title="Volume observé par taux de remise",labels={"remise":"Remise (%)","volume":"Quantité vendue"}),340)
        st.caption("Association descriptive : ce graphique ne prouve pas qu'une remise provoque davantage de ventes.")
    with cr:
        by_product = s.groupby("article")["montant_net_observe"].sum().sort_values(ascending=False)
        cumul = by_product.cumsum() / by_product.sum() * 100 if by_product.sum() > 0 else by_product * 0
        fraction = np.arange(1,len(cumul)+1)/len(cumul)*100
        fig=go.Figure()
        fig.add_trace(go.Scatter(x=fraction,y=cumul.values, mode="lines",name="Montant net cumulé", line=dict(color="#151515",width=3)))
        fig.add_shape(type="line",x0=20,x1=20,y0=0,y1=100,line=dict(color="#D8BB00",dash="dash"))
        fig.add_shape(type="line",x0=0,x1=100,y0=80,y1=80,line=dict(color="#D8BB00",dash="dot"))
        fig.update_layout(title="Courbe Pareto — concentration commerciale",xaxis_title="% d'articles (triés par contribution)",yaxis_title="% du montant net cumulé")
        plot(fig,340)
    st.markdown('<div class="insight">💡 <b>Lecture métier :</b> repérer la concentration des ventes, les secteurs qui contribuent le plus et les jours atypiques avant de formuler des hypothèses commerciales.</div>', unsafe_allow_html=True)
