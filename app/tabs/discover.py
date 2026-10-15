"""Onglet 02 : segments, carte factorielle, anomalies."""
import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from ui import plot


def render(ctx):
    items, active_ids, abc, segments = ctx.items, ctx.active_ids, ctx.abc, ctx.segments
    st.markdown('<div class="section-head"><div class="eyebrow">02 / DIAGNOSTIC INTELLIGENCE</div><h2>La carte secrète des produits</h2><p>Explorez les familles d’articles, les variables structurantes et les anomalies.</p></div>',unsafe_allow_html=True)
    st.caption("Les segments et les anomalies viennent de l’export du notebook. La carte ACP est recalculée ici sur six variables pour l’exploration visuelle ; elle ne reproduit pas l’ACP à 12 variables du notebook.")
    feat=["qte_totale","nb_lignes","nb_jours","nb_clients","remise_moyenne","ca_observe"]
    base=items.copy()
    scaler=StandardScaler()
    X=scaler.fit_transform(base[feat].fillna(0))
    pca=PCA(n_components=2,random_state=42)
    xy=pca.fit_transform(X)
    base["PC1"],base["PC2"]=xy[:,0],xy[:,1]
    base["segment"] = base["segment_complet"].astype(str)
    flt=base[base["article"].isin(active_ids)&base["classe_ABC"].isin(abc)&base["segment_complet"].isin(segments)]
    x,y,z=st.columns(3)
    x.metric("Articles visibles", len(flt))
    y.metric("Anomalies confirmées", int(flt["anomalie_confirmee"].fillna(False).sum()))
    z.metric("Variance des 2 axes (ACP recalculée)", f"{pca.explained_variance_ratio_[:2].sum():.1%}")
    fig=px.scatter(flt,x="PC1",y="PC2",color="segment",symbol="anomalie_confirmee",hover_data=["article","classe_ABC","qte_totale","nb_jours","ca_observe"],title="Carte factorielle interactive : survoler un article", opacity=.75,color_discrete_sequence=px.colors.qualitative.Set2)
    plot(fig,510)
    ca,cb=st.columns([1,1.3])
    with ca:
        contrib=pd.DataFrame(pca.components_.T**2*100,index=feat,columns=["Axe 1","Axe 2"]).reset_index(names="Variable")
        contrib=contrib.melt(id_vars="Variable",var_name="Axe",value_name="Contribution (%)")
        plot(px.bar(contrib,x="Variable",y="Contribution (%)",color="Axe",barmode="group",title="Contributions à chaque axe"),380)
    with cb:
        roll=flt.groupby("segment_complet").agg(articles=("article","count"),qte_mediane=("qte_totale","median"),jours_medians=("nb_jours","median"),montant_observe=("ca_observe","sum")).reset_index()
        st.subheader("Portrait des segments")
        st.dataframe(roll, hide_index=True, width="stretch")
        st.caption("Les segments viennent du notebook ; l’ACP présentée ici sert uniquement à les visualiser.")
    st.markdown('<div class="insight">🧩 <b>Lecture métier :</b> les anomalies ne sont pas forcément des erreurs : elles peuvent être des références stratégiques ou des comportements à investiguer.</div>',unsafe_allow_html=True)
