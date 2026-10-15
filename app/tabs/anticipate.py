"""Onglet 03 : exploration prédictive (résultats du notebook 05_prediction ; aucun modèle n'est entraîné ici)."""
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from loaders import load_optional
from ui import plot


def _fiabilite(bt_clf, bt_imp):
    """Sous-onglet « Fiabilité du modèle » : backtest de classification."""
    if bt_clf is None:
        st.info("backtest_classification.csv manquant.")
    else:
        st.markdown("**Question posée :** à une date donnée, un article sera-t-il vendu au moins une fois sur les **2 dates de vente suivantes** ? Le test est répété sur 4 coupures successives (23, 24, 26 et 27/12), chaque fois en n'utilisant que le passé.")
        best = bt_clf[bt_clf["modèle"]!="Base (prévalence)"].sort_values("AUC_moy",ascending=False).iloc[0]
        rule = bt_clf.loc[bt_clf["modèle"]=="Règle : vendu récemment"]
        m1,m2,m3 = st.columns(3)
        m1.metric("AUC du meilleur modèle", f"{best['AUC_moy']:.2f}", help="0,5 = hasard, 1 = parfait. Moyenne sur les 4 coupures.")
        m2.metric("Précision sur les 50 premiers", f"{best['prec50_moy']:.0%}", help="Parmi les 50 articles les mieux classés, part réellement revendue.")
        m3.metric("Revente en moyenne (hasard)", f"{best['prevalence']:.0%}", help="Part d'articles revendus quand on les choisit sans modèle.")
        g = bt_clf.sort_values("AUC_moy")
        fig = go.Figure(go.Bar(x=g["AUC_moy"], y=g["modèle"], orientation="h", marker_color="#171717",
                               error_x=dict(type="data", symmetric=False, array=g["AUC_max"]-g["AUC_moy"], arrayminus=g["AUC_moy"]-g["AUC_min"], color="#D5B900")))
        fig.add_vline(x=.5, line_dash="dash", line_color="#8B8B8B")
        fig.update_layout(title="AUC hors période d'entraînement (barre = min–max sur les 4 coupures)", xaxis=dict(range=[.4,.85], title="AUC"))
        plot(fig, 330)
        if not rule.empty:
            st.markdown(f'<div class="insight">💡 <b>Lecture :</b> le modèle repère nettement mieux que le hasard, mais sa performance (AUC {best["AUC_moy"]:.2f}) est proche de la règle simple « article vendu à la dernière date » (AUC {rule["AUC_moy"].iloc[0]:.2f}). Le signal vient surtout de la <b>récence</b>. Les trois modèles sont indiscernables compte tenu de l’écart entre coupures : aucun n’est déclaré meilleur.</div>', unsafe_allow_html=True)
        if bt_imp is not None:
            with st.expander("Quelles variables comptent ? (importance par permutation, dernière coupure)"):
                st.dataframe(bt_imp.sort_values("importance",ascending=False).round(4), hide_index=True, width="stretch")
                st.caption("Valeurs proches de zéro : aucune variable ne ressort nettement. Cohérent avec un signal faible sur 12 dates.")


def _liste_a_surveiller(pred, ctx):
    """Sous-onglet « Liste à surveiller » : probabilités de revente filtrables."""
    items, f, abc = ctx.items, ctx.f, ctx.abc
    if pred is None:
        st.info("predictions.csv manquant.")
    else:
        st.markdown("Probabilité de revente sur les **2 prochaines dates de vente**, calculée à partir de l'état du catalogue au 31/12/2019. À utiliser comme **liste courte à vérifier**, pas comme prévision individuelle.")
        pr = pred.merge(items[["article","segment_complet","ca_observe","nb_jours"]], on="article", how="left")
        pr = pr[pr["article"].isin(f["article"]) & pr["classe_abc"].isin(abc)]
        seuil = st.slider("Probabilité minimale de revente", 0.0, 1.0, 0.7, 0.05)
        prio = st.multiselect("Priorité", sorted(pr["priorite"].unique()), default=sorted(pr["priorite"].unique()))
        lst = pr[(pr["proba_revente"]>=seuil) & pr["priorite"].isin(prio)].sort_values("proba_revente",ascending=False)
        k1,k2 = st.columns(2)
        k1.metric("Articles dans la liste", len(lst))
        k2.metric("Quantité prévue cumulée", f"{lst['qte_prevue'].sum():,.0f}".replace(","," "), help="Somme des quantités prévues sur 2 dates. Prévision peu fiable (voir onglet Quantités).")
        if lst.empty:
            st.info("Aucun article ne satisfait ces critères.")
        else:
            fig = px.histogram(lst, x="proba_revente", nbins=20, color="classe_abc", title="Distribution des probabilités de revente", labels={"proba_revente":"Probabilité de revente"}, color_discrete_sequence=["#171717","#D5B900","#8B8B8B"])
            plot(fig, 320)
            st.dataframe(lst[["article","classe_abc","proba_revente","qte_prevue","priorite","segment_complet","ca_observe","nb_jours"]].round(3), hide_index=True, width="stretch")
            st.download_button("⬇️ Exporter la liste à surveiller", data=lst.to_csv(index=False).encode("utf-8-sig"), file_name="liste_articles_a_surveiller.csv", mime="text/csv")
        st.caption("Les filtres du panneau latéral (période, secteurs, classes ABC, segments) s'appliquent ; la probabilité reste calculée sur toutes les données.")


def _quantites(bt_reg):
    """Sous-onglet « Quantités » : régression contre règles naïves."""
    if bt_reg is None:
        st.info("backtest_regression.csv manquant.")
    else:
        st.markdown("**Question posée :** quelle quantité sera vendue sur les 2 dates suivantes ? Quatre méthodes sont comparées, dont deux règles naïves.")
        t = bt_reg.rename(columns={"modèle":"Méthode","MAE_log":"Erreur (échelle log)","MAE_unités":"Erreur moyenne (unités)","Spearman":"Corrélation de rang","capture_top50":"Quantité future captée par le top 50"})
        st.dataframe(t.round(3), hide_index=True, width="stretch")
        fig = px.bar(bt_reg.sort_values("capture_top50"), x="capture_top50", y="modèle", orientation="h", title="Part de la quantité future captée par les 50 articles les mieux classés", labels={"capture_top50":"Part captée","modèle":""})
        fig.update_traces(marker_color="#171717"); fig.update_layout(xaxis_tickformat=".0%")
        plot(fig, 300)
        st.markdown('<div class="insight">💡 <b>Lecture :</b> aucun modèle ne bat clairement les règles simples (même quantité que les deux dernières dates, ou rythme moyen). Les corrélations de rang (~0,35) sont modestes : on ordonne grossièrement les articles, on ne prévoit pas leurs quantités. Des mois d’historique sont nécessaires pour faire mieux.</div>', unsafe_allow_html=True)


def _remises(diag):
    """Sous-onglet « Remises » : l'effet d'une remise est-il identifiable ?"""
    if diag is None:
        st.info("diagnostic_remise.csv manquant.")
    else:
        dg = diag.set_index("indicateur")["valeur"]
        st.markdown("**Question posée :** peut-on estimer l'effet d'une remise sur les volumes ? Avant de modéliser, on vérifie si les données le permettent.")
        r1,r2,r3 = st.columns(3)
        r1.metric("Remise expliquée par le secteur client", f"{dg['eta2_remise_secteur']:.0%}", help="η² : part de la variance de la remise qui s'explique uniquement par le secteur.")
        r2.metric("Couples article × secteur à prix unique", f"{dg['part_prix_unique']:.0%}", help="Le prix ne varie presque jamais : élasticité-prix non estimable.")
        r3.metric("Effet de +10 pts de remise", f"{dg['effet_remise_10pts_pct']:+.0f} %", help=f"Intervalle à 95 % : [{dg['ic_bas_pct']:+.0f} %, {dg['ic_haut_pct']:+.0f} %], secteurs C et K seulement ({int(dg['lignes_modele'])} lignes).")
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=[dg["effet_remise_10pts_pct"]], y=["+10 points de remise"], mode="markers", marker=dict(size=14,color="#171717"),
                                 error_x=dict(type="data", symmetric=False, array=[dg["ic_haut_pct"]-dg["effet_remise_10pts_pct"]], arrayminus=[dg["effet_remise_10pts_pct"]-dg["ic_bas_pct"]], color="#D5B900", thickness=3)))
        fig.add_vline(x=0, line_dash="dash", line_color="#8B8B8B")
        fig.update_layout(title="Association remise → quantité, intervalle de confiance à 95 %", xaxis_title="Variation de quantité (%)", showlegend=False)
        plot(fig, 260)
        st.markdown('<div class="insight">💡 <b>Lecture :</b> la remise est un attribut du secteur client (A : 25 %, B : 30 %, EXPORT : 40 %…), pas un levier appliqué article par article. Sur les seuls secteurs où elle varie, l’intervalle contient zéro : <b>aucun effet détectable</b>. Mesurer l’effet d’une remise demanderait un test A/B.</div>', unsafe_allow_html=True)


def _radar(f):
    """Radar d'activité historique (score heuristique, non prédictif)."""
    with st.expander("Radar d'activité historique (score heuristique, non prédictif)"):
        q=f[["article","nb_jours","nb_lignes","nb_clients","qte_totale","ca_observe","classe_ABC"]].copy()
        q["score_activite_historique"]=100*(.40*q["nb_jours"].rank(pct=True)+.35*q["nb_lignes"].rank(pct=True)+.25*q["nb_clients"].rank(pct=True))
        q=q.sort_values("score_activite_historique",ascending=False)
        st.dataframe(q.head(20).round(1), width="stretch", hide_index=True)
        st.caption("Score calculé sur les données passées, **pas** une probabilité de vente future.")
    st.markdown('<div class="insight">🔭 <b>Étape future :</b> collecter plusieurs mois de transactions avec identifiant de commande, coûts et stocks, puis revalider les modèles par découpages chronologiques successifs.</div>', unsafe_allow_html=True)


def render(ctx):
    st.markdown('<div class="section-head"><div class="eyebrow">03 / PREDICTIVE EXPLORATION</div><h2>Lire les signaux du futur</h2><p>Quels articles seront revendus ? Ce que les modèles du notebook permettent, et ne permettent pas, d’affirmer.</p></div>',unsafe_allow_html=True)
    st.warning("Résultats **exploratoires** : l'historique couvre 12 dates de vente (13 au 31 décembre 2019), période de fêtes incluse. Le dashboard n'entraîne aucun modèle ; il affiche les résultats calculés dans le notebook 05_prediction.")
    pred = load_optional("predictions.csv")
    bt_clf = load_optional("backtest_classification.csv")
    bt_reg = load_optional("backtest_regression.csv")
    bt_imp = load_optional("importance_variables.csv")
    diag = load_optional("diagnostic_remise.csv")
    if pred is None or bt_clf is None:
        st.info("Exports prédictifs introuvables. Réexécuter le notebook 05_prediction : il écrit les fichiers dans data/processed/.")


    P1, P2, P3, P4 = st.tabs(["Fiabilité du modèle", "Liste à surveiller", "Quantités", "Remises"])
    with P1:
        _fiabilite(bt_clf, bt_imp)
    with P2:
        _liste_a_surveiller(pred, ctx)
    with P3:
        _quantites(bt_reg)
    with P4:
        _remises(diag)
    _radar(ctx.f)
