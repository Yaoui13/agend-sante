import os

# ===========================
# DASHBOARD FINAL — AGENDA SANTÉ (Version enrichie)
# ===========================

output_dir = "outputs"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "dashboard_final.html")

html = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Agenda Santé — Anticiper, Prévoir et Agir</title>
    <style>
        body { font-family: 'Inter', sans-serif; background-color: #f9fafb; color: #1f2937; margin: 0; padding: 0; }
        header { background: linear-gradient(135deg, #2563eb, #60a5fa); color: white; text-align: center; padding: 2.5rem 1rem; box-shadow: 0 2px 10px rgba(0,0,0,0.15); }
        header h1 { font-size: 2rem; margin: 0; }
        header p { margin-top: 0.5rem; font-size: 1.1rem; }
        main { max-width: 1100px; margin: 2rem auto; padding: 0 1rem 2rem 1rem; }
        section { background: white; border-radius: 15px; box-shadow: 0 3px 8px rgba(0,0,0,0.08); padding: 1.8rem; margin-bottom: 2rem; }
        h2 { color: #1e40af; border-bottom: 3px solid #3b82f6; padding-bottom: 0.4rem; margin-top: 0; }
        h3 { color: #374151; }
        img { width: 100%; border-radius: 12px; margin: 1rem 0; }
        p, ul { line-height: 1.6; font-size: 1rem; }
        footer { text-align: center; padding: 2rem; background: #f1f5f9; color: #475569; font-size: 0.95rem; }
        .competences { background: #eff6ff; border-left: 4px solid #3b82f6; padding: 0.8rem 1rem; border-radius: 10px; margin-bottom: 1rem; }
        .langages { background: #fef9c3; border-left: 4px solid #facc15; padding: 0.8rem 1rem; border-radius: 10px; margin-top: 1rem; }
    </style>
</head>
<body>
<header>
    <h1>Agenda Santé — Anticiper, Prévoir et Agir</h1>
    <p>Analyse et modélisation prédictive pour renforcer la prévention vaccinale en France</p>
</header>

<main>

    <section>
        <h2>💡 1. Pourquoi ce projet ?</h2>
        <div class="competences">
            <b>🧠 Compétences :</b><br>
            functional_delivery — projet complet et exploitable<br>
            clarity — objectif clairement formulé<br>
            biz_storytelling — contextualisation narrative<br>
            documentation — justification de la démarche
        </div>
        <p>Chaque hiver, la grippe provoque des milliers d’hospitalisations évitables. L’objectif d’<b>Agenda Santé</b> est d’anticiper ces vagues grâce à l’analyse et la modélisation prédictive des données de santé publique.</p>
        <p>Cette introduction montre la capacité à raconter un problème de santé publique à travers les données, et à transformer un sujet technique en enjeu compréhensible et utile.</p>
        <div class="langages">
            ⚙️ <b>Langage / outils :</b><br>
            Rédaction structurée avec balises HTML5 (<code>&lt;section&gt;</code>, <code>&lt;header&gt;</code>) pour la lisibilité du dashboard et cohérence de la documentation projet.
        </div>
    </section>

    <section>
        <h2>📈 2. Évolution nationale de l’activité épidémique (IAS)</h2>
        <div class="competences">
            <b>🧠 Compétences :</b><br>
            data_preprocess — nettoyage et préparation des données<br>
            ml_models — modèle de prévision (Prophet)<br>
            biz_insights — extraction de tendances pertinentes<br>
            viz_readability — visualisation claire et accessible
        </div>
        <img src="../image/graph 1.png" alt="Évolution IAS">
        <p>Ce graphique montre la dynamique hebdomadaire de l’activité épidémique. En combinant historique, prédiction et incertitude, le modèle permet d’anticiper les semaines critiques.</p>
        <div class="langages">
            ⚙️ <b>Langage / outils :</b><br>
            Traitement des données sous <b>Pandas</b>, modélisation avec <b>Facebook Prophet</b>, visualisation sous <b>Matplotlib</b>.
        </div>
    </section>

    <section>
        <h2>🗺️ 3. Analyse régionale — Fiabilité des prévisions</h2>
        <div class="competences">
            <b>🧠 Compétences :</b><br>
            data_homogenization — uniformisation des données régionales<br>
            viz_suitability — choix du bon format<br>
            biz_actions — application des résultats à la prise de décision
        </div>
        <img src="../image/graph 2.png" alt="Fiabilité régionale MAE">
        <p>Ce tableau compare la fiabilité du modèle entre les régions (MAE). Les zones vertes indiquent une bonne concordance entre prévisions et observations. Les régions avec écarts élevés sont à surveiller.</p>
        <div class="langages">
            ⚙️ <b>Langage / outils :</b><br>
            Calculs réalisés avec <b>Numpy / Pandas</b>, affichage via <b>Seaborn heatmap</b>, intégration dans le dashboard HTML.
        </div>
    </section>

    <section>
        <h2>👥 4. Taux d’urgences par classe d’âge</h2>
        <div class="competences">
            <b>🧠 Compétences :</b><br>
            data_privacy — agrégation pour éviter l’identification<br>
            data_ethics — usage responsable des données<br>
            biz_storytelling — narration centrée sur les populations à risque<br>
            viz_variety — diversification des types de graphiques
        </div>
        <img src="../image/graph 3.png" alt="Urgences par âge">
        <p>Ce graphique illustre ta compréhension éthique et analytique : tu montres des tendances sans exposer d’individus. L’analyse par tranche d’âge renforce la valeur sociétale du projet.</p>
        <div class="langages">
            ⚙️ <b>Langage / outils :</b><br>
            Agrégation via <b>groupby()</b> (Pandas), normalisation, visualisation multi-lignes sous <b>Matplotlib</b>.
        </div>
    </section>

    <section>
        <h2>💉 5. Couverture vaccinale et prévision</h2>
        <div class="competences">
            <b>🧠 Compétences :</b><br>
            data_preprocess — exploitation de séries historiques<br>
            biz_actions — transformer l’analyse en action publique<br>
            viz_readability — visualisation intuitive
        </div>
        <img src="../image/graph 4.png" alt="Couverture vaccinale 65+">
        <p>Cette partie montre la capacité à connecter des données vaccinales à un modèle prédictif. Le message “hausse de +5 points = 250 cas évités” traduit parfaitement la donnée en impact réel.</p>
        <div class="langages">
            ⚙️ <b>Langage / outils :</b><br>
            Régression linéaire et scénarios simulés en <b>Python</b>, affichés en <b>bar chart</b> avec <code>ax.bar_label()</code>.
        </div>
    </section>

    <section>
        <h2>🧩 6. Quadrants — Identifier les zones prioritaires</h2>
        <div class="competences">
            <b>🧠 Compétences :</b><br>
            creativity — design original<br>
            viz_variety — usage d’un scatter plot analytique<br>
            biz_actions — détection des zones prioritaires
        </div>
        <img src="../image/graph 7.png" alt="Quadrants couverture vs urgences">
        <p>En croisant couverture vaccinale et taux d’urgences, tu appliques une logique de quadrant décisionnel typique en data science appliquée.</p>
        <div class="langages">
            ⚙️ <b>Langage / outils :</b><br>
            Création du <b>scatter plot</b> sous Matplotlib, lignes de moyenne (<code>plt.axhline</code>, <code>plt.axvline</code>), repérage automatique des zones critiques.
        </div>
    </section>

    <section>
        <h2>📱 7. Application Figma — Agenda Santé mobile</h2>
        <div class="competences">
            <b>🧠 Compétences :</b><br>
            portability — accessibilité sur mobile<br>
            functional_delivery — intégration concrète de la donnée<br>
            tooling — conception UX<br>
            creativity — innovation d’usage
        </div>
        <p>La maquette démontre la capacité à transformer la data en expérience utilisateur. L’interface mobile fait le pont entre modèle prédictif et utilisateur final.</p>
        <div class="langages">
            ⚙️ <b>Langage / outils :</b><br>
            Prototype <b>Figma AI</b> : design responsive, intégration UI (cards, icons, alerts) cohérents avec la charte du dashboard.
        </div>
    </section>

    <section>
        <h2>🧠 8. Synthèse et perspectives</h2>
        <div class="competences">
            <b>🧠 Compétences :</b><br>
            documentation — restitution claire<br>
            clarity — synthèse fluide<br>
            biz_storytelling — narration cohérente<br>
            data_ethics — responsabilité et équité
        </div>
        <p>La conclusion montre que tu maîtrises la mise en récit complète d’un projet data : de la collecte à la décision. Tu relies la technologie à l’humain, tout en respectant la confidentialité.</p>
        <div class="langages">
            ⚙️ <b>Langage / outils :</b><br>
            Structure finale en <b>HTML sémantique</b> avec <code>&lt;ul&gt;</code> et <code>&lt;li&gt;</code> pour présenter les actions concrètes (vaccibus, notifications, accessibilité).
        </div>
    </section>

</main>

<footer>
    Epitech Marseille © 2025
</footer>
</body>
</html>
"""

with open(output_path, "w", encoding="utf-8") as f:
    f.write(html)

print("✅ Dashboard final enrichi généré avec succès →", output_path)
