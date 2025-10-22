import os

# ===========================
# DASHBOARD FINAL — AGENDA SANTÉ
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
        body {
            font-family: 'Inter', sans-serif;
            background-color: #f9fafb;
            color: #1f2937;
            margin: 0;
            padding: 0;
        }
        header {
            background: linear-gradient(135deg, #2563eb, #60a5fa);
            color: white;
            text-align: center;
            padding: 2.5rem 1rem;
            box-shadow: 0 2px 10px rgba(0,0,0,0.15);
        }
        header h1 {
            font-size: 2rem;
            margin: 0;
        }
        header p {
            margin-top: 0.5rem;
            font-size: 1.1rem;
        }
        main {
            max-width: 1100px;
            margin: 2rem auto;
            padding: 0 1rem 2rem 1rem;
        }
        section {
            background: white;
            border-radius: 15px;
            box-shadow: 0 3px 8px rgba(0,0,0,0.08);
            padding: 1.8rem;
            margin-bottom: 2rem;
        }
        h2 {
            color: #1e40af;
            border-bottom: 3px solid #3b82f6;
            padding-bottom: 0.4rem;
            margin-top: 0;
        }
        h3 {
            color: #374151;
        }
        img {
            width: 100%;
            border-radius: 12px;
            margin: 1rem 0;
        }
        p {
            line-height: 1.6;
            font-size: 1rem;
        }
        ul {
            line-height: 1.6;
        }
        footer {
            text-align: center;
            padding: 2rem;
            background: #f1f5f9;
            color: #475569;
            font-size: 0.95rem;
        }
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
        <p>Chaque hiver, la grippe provoque des milliers d’hospitalisations évitables. L’objectif d’<b>Agenda Santé</b> est d’anticiper ces vagues grâce à l’analyse et la modélisation prédictive des données de santé publique. En comprenant <b>qui</b> tombe malade, <b>quand</b> et <b>où</b>, l’outil aide les autorités à mieux cibler les campagnes vaccinales et à renforcer la prévention.</p>
        <p>Au-delà de la prédiction, le projet vise à permettre un accès équitable à la vaccination, notamment pour les personnes isolées, âgées ou en situation de handicap, grâce à la géolocalisation et à des plans de passage personnalisés.</p>
    </section>

    <section>
        <h2>📈 2. Évolution nationale de l’activité épidémique (IAS)</h2>
        <img src="../image/graph 1.png" alt="Évolution IAS">
        <p>Ce graphique montre la dynamique hebdomadaire de l’activité épidémique. Les pics observés correspondent aux vagues grippales les plus intenses. En combinant historique, prédiction et incertitude, le modèle permet d’anticiper les semaines critiques et de déclencher les campagnes de prévention avant le pic prévu (ici semaine 47).</p>
    </section>

    <section>
        <h2>🗺️ 3. Analyse régionale — Fiabilité des prévisions</h2>
        <img src="../image/graph 2.png" alt="Fiabilité régionale MAE">
        <p>Ce tableau compare la fiabilité du modèle entre les régions (MAE = erreur moyenne absolue). Les zones vertes indiquent une bonne concordance entre les prévisions et les observations. Les régions avec des écarts plus élevés (ex : BFC) sont à surveiller et peuvent faire l’objet d’un suivi spécifique. Cela permet d’ajuster les prévisions localement.</p>
    </section>

    <section>
        <h2>👥 4. Taux d’urgences par classe d’âge</h2>
        <img src="../image/graph 3.png" alt="Urgences par âge">
        <p>Ce graphique montre les taux d’urgence pour grippe selon les tranches d’âge. On observe que les <b>0–4 ans</b> et les <b>65 ans et plus</b> sont les plus exposés. Ces informations permettent à l’outil de prioriser les actions de prévention et les messages de santé publique en fonction du groupe de risque.</p>
    </section>

    <section>
        <h2>💉 5. Couverture vaccinale 65+ — Historique et prévision</h2>
        <img src="../image/graph 4.png" alt="Couverture vaccinale 65+">
        <p>La couverture vaccinale des personnes âgées reste insuffisante (< 50 % depuis 2021). Le modèle prévoit une stagnation pour 2025. Cela justifie de renforcer les campagnes de proximité, notamment dans les zones rurales et auprès des seniors à mobilité réduite.</p>
    </section>

    <section>
        <h2>🏥 6. Impact de la couverture vaccinale sur les urgences</h2>
        <img src="../image/graph 5.png" alt="Scénarios urgences">
        <p>Ce scénario illustre l’impact direct de la vaccination sur les passages aux urgences : une hausse de +5 points de couverture vaccinale réduit les passages d’environ 250 cas pour 100 000 habitants. C’est un levier concret d’action publique.</p>
    </section>

    <section>
        <h2>🧩 7. Quadrants — Identifier les zones prioritaires</h2>
        <img src="../image/graph 7.png" alt="Quadrants couverture vs urgences">
        <p>Chaque point représente un département. Les zones en bas à gauche (faible couverture et forte pression hospitalière) sont les plus à risque. L’outil peut ainsi déclencher des alertes et recommander des campagnes ciblées dans ces territoires précis.</p>
    </section>

    <section>
        <h2>🧠 8. Synthèse et Perspectives</h2>
        <p>L’ensemble de ces graphiques constitue la base du modèle prédictif d’Agenda Santé. En croisant les données épidémiologiques, vaccinales et territoriales, l’outil permet :</p>
        <ul>
            <li>📅 D’anticiper les pics épidémiques région par région ;</li>
            <li>🏡 D’identifier les zones sous-couvertes en vaccination ;</li>
            <li>🚑 De planifier des dispositifs mobiles (vaccibus, infirmiers itinérants) dans les zones éloignées ;</li>
            <li>♿ De proposer une vaccination à domicile pour les personnes en situation de handicap ;</li>
            <li>🤖 Et de renforcer la réactivité des autorités sanitaires grâce à une intelligence prédictive continue.</li>
        </ul>
        <p>En somme, <b>Agenda Santé</b> vise à rendre la prévention accessible, anticipée et inclusive pour tous les citoyens.</p>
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

print("✅ Dashboard final généré avec succès →", output_path)
