import pandas as pd
import numpy as np
import os

print("🔧 Préparation des données réelles – Agenda Santé Hackathon")

# === 1. Chemins d’accès ===
BASE_DIR = "data"
FILE_REGION = os.path.join(BASE_DIR, "fusion_urgences_vaccination_region.csv")
FILE_DEP = os.path.join(BASE_DIR, "fusion_urgences_vaccination_departement.csv")
OUT_FILE = os.path.join(BASE_DIR, "epidemio_clean.csv")

# === 2. Chargement des fichiers ===
print("📂 Chargement des données régionales et départementales...")
df_region = pd.read_csv(FILE_REGION, sep=",")
df_dep = pd.read_csv(FILE_DEP, sep=",")

print(f"✅ Région : {df_region.shape[0]} lignes")
print(f"✅ Département : {df_dep.shape[0]} lignes")

# === 3. Harmonisation des colonnes ===
def clean_columns(df):
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace("é", "e")
        .str.replace("è", "e")
        .str.replace("ê", "e")
        .str.replace("à", "a")
        .str.replace("â", "a")
        .str.replace("ô", "o")
        .str.replace("î", "i")
        .str.replace("ï", "i")
        .str.replace("ç", "c")
        .str.replace(" ", "_")
    )
    return df

df_region = clean_columns(df_region)
df_dep = clean_columns(df_dep)

# === 4. Détection automatique des colonnes principales ===
def detect_and_rename(df, name_hint, new_name):
    for c in df.columns:
        if name_hint in c:
            df.rename(columns={c: new_name}, inplace=True)
            return
    print(f"⚠️ Avertissement : colonne '{new_name}' non trouvée dans le fichier ({name_hint}).")

# Détection de la colonne région et date
detect_and_rename(df_region, "region", "region")
detect_and_rename(df_region, "jour", "date")
detect_and_rename(df_region, "date", "date")

detect_and_rename(df_dep, "region", "region")
detect_and_rename(df_dep, "jour", "date")
detect_and_rename(df_dep, "date", "date")

# === 5. Conversion de la colonne date ===
for df in [df_region, df_dep]:
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

# === 6. Ajout d’indicateurs ===
df_region["type"] = "region"
df_dep["type"] = "departement"

# === 7. Normalisation des valeurs numériques ===
def clean_numeric(df):
    for col in df.select_dtypes(include=["object"]).columns:
        try:
            df[col] = (
                df[col]
                .astype(str)
                .str.replace(",", ".")
                .str.replace("%", "")
                .astype(float)
            )
        except Exception:
            continue
    return df

df_region = clean_numeric(df_region)
df_dep = clean_numeric(df_dep)

# === 8. Fusion des deux sources ===
print("🔗 Fusion des données régionales et départementales...")
common_cols = list(set(df_region.columns).intersection(set(df_dep.columns)))
df_merged = pd.concat([df_region[common_cols], df_dep[common_cols]], ignore_index=True)

# === 9. Nettoyage final ===
if "region" in df_merged.columns:
    df_merged["region"] = df_merged["region"].fillna("Non spécifié").astype(str)
else:
    print("⚠️ Colonne 'region' absente du jeu de données fusionné.")

if "date" in df_merged.columns:
    df_merged = df_merged.sort_values("date")

# Suppression des doublons éventuels
if "region" in df_merged.columns and "date" in df_merged.columns:
    df_merged = df_merged.drop_duplicates(subset=["date", "region"], keep="last")

# === 10. Sauvegarde du jeu de données nettoyé ===
df_merged.to_csv(OUT_FILE, index=False)
print(f"✅ Données consolidées sauvegardées → {OUT_FILE}")

# === 11. Résumé ===
print("\n📊 Résumé du jeu de données :")
print(df_merged.head())
print("\n🔢 Dimensions finales :", df_merged.shape)
