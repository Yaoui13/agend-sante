import os
import io
import base64
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from prophet import Prophet
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

print("🚀 Entraînement des modèles réels — Agenda Santé")

# === 1. Chargement des données propres ===
DATA_PATH = "data/epidemio_clean.csv"
df = pd.read_csv(DATA_PATH)
os.makedirs("outputs", exist_ok=True)

print(f"✅ Données chargées : {len(df)} lignes, {len(df.columns)} colonnes")

# === 2. Modèle national Prophet (évolution IAS) ===
print("📈 Modèle Prophet (niveau national)")
nat = df.copy()
nat["date"] = pd.to_datetime(df.iloc[:, 0], errors="coerce")
nat = nat.groupby("date", as_index=False).mean(numeric_only=True)

nat = nat.rename(columns={"date": "ds"})
nat["y"] = nat[nat.select_dtypes(include="number").columns].mean(axis=1)

m_nat = Prophet(yearly_seasonality=True, weekly_seasonality=False)
m_nat.fit(nat[["ds", "y"]])

future = m_nat.make_future_dataframe(periods=8, freq="W")
forecast = m_nat.predict(future)

# === 3. Sauvegarde du graphique Prophet ===
plt.figure(figsize=(10, 5))
plt.plot(nat["ds"], nat["y"], color="#2563eb", label="Historique")
plt.plot(forecast["ds"], forecast["yhat"], color="#f97316", linestyle="--", label="Prévision")
plt.fill_between(forecast["ds"], forecast["yhat_lower"], forecast["yhat_upper"], color="#fde68a", alpha=0.4)
plt.title("Évolution nationale IAS — Prophet")
plt.legend()
plt.tight_layout()

buf = io.BytesIO()
plt.savefig(buf, format="png", dpi=160)
plt.close()
buf.seek(0)
png_b64 = base64.b64encode(buf.read()).decode("utf-8")

with open("outputs/national_forecast.png", "wb") as f:
    f.write(base64.b64decode(png_b64))

print("✅ Graphique national enregistré → outputs/national_forecast.png")

# === 4. Modèle régional RandomForest (comparatif régions) ===
print("🤖 Entraînement RandomForest par région")

# On détecte automatiquement les colonnes utiles
possible_features = [c for c in df.columns if any(k in c.lower() for k in ["vacc", "dose", "temp", "65", "ias"])]
if "region" not in df.columns:
    print("⚠️ Colonne 'region' absente, ajout d’un identifiant factice")
    df["region"] = "France"

regions = df["region"].unique()
results = []
feature_importances = []

for r in regions:
    sub = df[df["region"] == r].copy()
    if len(sub) < 20:
        continue

    y = sub.iloc[:, 1].fillna(0)
    X = sub.select_dtypes(include="number").fillna(0)
    if len(X.columns) < 3:
        continue

    split = int(len(X) * 0.8)
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]

    rf = RandomForestRegressor(n_estimators=200, random_state=42)
    rf.fit(X_train, y_train)
    y_pred = rf.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    results.append({"region": r, "MAE": mae})

    feature_importances.append(rf.feature_importances_)

region_mae = pd.DataFrame(results)
region_mae.to_csv("outputs/mae_region.csv", index=False)

if feature_importances:
    mean_importance = np.mean(feature_importances, axis=0)
    features = X.columns[:len(mean_importance)]
    imp_df = pd.DataFrame({"feature": features, "importance": mean_importance})
    imp_df.to_csv("outputs/feature_importance.csv", index=False)
    print("✅ Importance des variables sauvegardée → outputs/feature_importance.csv")

# === 5. Indicateurs clés ===
peak_row = forecast.loc[forecast["yhat"].idxmax()]
peak_date = pd.to_datetime(peak_row["ds"]).date()
peak_level = float(peak_row["yhat"])

print(f"""
📊 Synthèse des résultats :
- Pic prédit : {peak_date} (niveau IAS ≈ {peak_level:.1f})
- Moyenne MAE régionale : {region_mae['MAE'].mean():.2f}
- Nombre de régions entraînées : {len(region_mae)}
""")

# === 6. Sauvegarde JSON pour dashboard ===
summary = {
    "peak_date": str(peak_date),
    "peak_level": peak_level,
    "mae_mean": float(region_mae["MAE"].mean()),
    "regions_trained": int(len(region_mae)),
}

import json
with open("outputs/results_summary.json", "w") as f:
    json.dump(summary, f, indent=2)

print("✅ Résumé sauvegardé → outputs/results_summary.json")
print("🏁 Entraînement terminé.")
