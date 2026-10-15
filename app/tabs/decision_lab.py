"""Onglet 04 : laboratoire de décisions (pondérations interactives)."""
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

from ui import euro, plot


def render(ctx):
    items, active_ids, abc, segments = ctx.items, ctx.active_ids, ctx.abc, ctx.segments
    st.markdown('<div class="section-head"><div class="eyebrow">04 / THE DECISION EXPERIENCE</div><h2>Votre laboratoire de décisions</h2><p>Changez les priorités métier et voyez les recommandations se réorganiser instantanément.</p></div>',unsafe_allow_html=True)
    st.write("**Decision Lab :** les indicateurs sont normalisés par rang parmi les articles du notebook. Tu peux modifier les pondérations : les priorités changent en direct, sans inventer de résultats financiers.")
    a,b,c=st.columns(3)
    with a: w_value=st.slider("Poids de la valeur commerciale",0,100,45,5)
    with b: w_reg=st.slider("Poids de la régularité",0,100,35,5)
    with c: w_div=st.slider("Poids de la diversification clients",0,100,20,5)
    total=w_value+w_reg+w_div
    if total==0:
        st.warning("Sélectionne au moins un poids supérieur à zéro.")
        st.stop()
    res=items.copy()
    for col,out in [("ca_observe","valeur"),("nb_jours","regularite"),("nb_clients","diversification")]:
        res[out]=res[col].rank(pct=True)*100
    res["score"]=(w_value*res["valeur"]+w_reg*res["regularite"]+w_div*res["diversification"])/total
    res["priorite_simulee"]=pd.cut(res["score"],[-1,40,70,101],labels=["Réexaminer","Surveiller","Priorité forte"])
    res=res[res["article"].isin(active_ids)&res["classe_ABC"].isin(abc)&res["segment_complet"].isin(segments)]
    a,b,c=st.columns(3)
    a.metric("Priorités fortes",int((res["priorite_simulee"]=="Priorité forte").sum()))
    b.metric("À surveiller",int((res["priorite_simulee"]=="Surveiller").sum()))
    c.metric("À réexaminer",int((res["priorite_simulee"]=="Réexaminer").sum()))
    res["montant_log1p"] = np.log1p(res["ca_observe"].clip(lower=0))
    fig=px.scatter(res,x="nb_jours",y="montant_log1p",color="priorite_simulee",size="qte_totale",size_max=32,hover_data=["article","score","classe_ABC","action","ca_observe"],title="Valeur × régularité", labels={"montant_log1p":"log(1 + montant net observé)","nb_jours":"Jours actifs"},color_discrete_map={"Priorité forte":"#141414","Surveiller":"#D2B900","Réexaminer":"#9A9A9A"})
    plot(fig,500)
    if res.empty:
        st.info("Aucun article pour les filtres actifs.")
        st.stop()
    selected=st.selectbox("Inspecter un article et sa décision",options=res.sort_values("score",ascending=False)["article"].tolist())
    row=res.loc[res.article==selected].iloc[0]
    c1,c2,c3,c4=st.columns(4)
    c1.metric("Score simulé",f"{row['score']:.1f} / 100")
    c2.metric("Montant net",euro(row["ca_observe"]))
    c3.metric("Jours actifs",int(row["nb_jours"]))
    c4.metric("Classe ABC",str(row["classe_ABC"]))
    st.success(f"**Décision issue des poids choisis : {row['priorite_simulee']}**")
    st.info(f"**Action suggérée dans ANAD | VERSION FINALE :** {row['action']}. Ces deux indications sont différentes : la première est un scénario interactif, la seconde provient du fichier du projet.")
    st.subheader("Résultats de priorisation exportables")
    show=["article","classe_ABC","segment_complet","ca_observe","nb_jours","nb_clients","anomalie_confirmee","score","priorite_simulee","action"]
    result=res[show].sort_values("score",ascending=False)
    st.dataframe(result, hide_index=True, width="stretch")
    st.download_button("⬇️ Exporter les priorités simulées",data=result.to_csv(index=False).encode("utf-8-sig"),file_name="priorites_simulees_dashboard.csv",mime="text/csv")
    st.caption("Important : aucun coût, niveau de stock, marge, élasticité ou effet causal de remise n'est connu. Ne pas interpréter le score comme un profit ou un gain garanti.")
