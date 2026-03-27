# ✈️ Dashboard Incidents Aéronautiques

Dashboard interactif développé avec **Streamlit** pour la visualisation, l’analyse et le suivi des incidents aéronautiques.

Connecté à une base de données **PostgreSQL** contenant les informations sur les incidents, aéronefs, causes, mesures correctives, centres ATS, etc.

---

## 🚀 Fonctionnalités principales

* **KPIs clés** :

  * Total des incidents
  * Incidents graves
  * Nombre de compagnies concernées
  * Centres ATS

* **Filtres dynamiques** :

  * Plage de dates (date min / date max)
  * Gravité de l’incident
  * Compagnie aérienne

* **Visualisations interactives** :

  * Évolution temporelle des incidents (histogramme)
  * Top 10 des compagnies les plus concernées
  * Répartition des incidents par cause (diagramme circulaire)

* **Tableau détaillé** des incidents avec filtrage en temps réel

* **Vue détaillée** d’un incident sélectionné (format JSON)

* Connexion sécurisée et performante à PostgreSQL

---

## 🛠️ Technologies utilisées

* **Streamlit** – Framework Python pour créer l’interface web
* **Pandas** – Traitement et manipulation des données
* **Plotly Express** – Création de graphiques interactifs
* **PostgreSQL** – Base de données
* **SQLAlchemy + psycopg2** – Connexion à la base de données

---

## 📁 Structure du projet

```
dashboard-incidents-aeronautiques/
├── app.py                      # Application principale Streamlit
├── .streamlit/
│   └── secrets.toml            # Configuration de connexion à la base (NE PAS committer)
├── README.md
├── requirements.txt
├── .gitignore
```

---

## ⚙️ Installation et Lancement

### 1. Cloner le projet

```bash
git clone <URL_DE_VOTRE_REPO>
cd dashboard-incidents-aeronautiques
```

### 2. Créer et activer l’environnement virtuel

#### Windows :

```bash
python -m venv env
env\Scripts\activate
```

#### Linux / macOS :

```bash
python3 -m venv env
source env/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configurer la connexion à PostgreSQL

Créer le dossier `.streamlit` puis le fichier `secrets.toml` :

```bash
mkdir .streamlit
```

Fichier : `.streamlit/secrets.toml`

```toml
[connections.postgresql]
host = "localhost"
port = "5432"
database = "nom_de_votre_base"
username = "admin"
password = "votre_mot_de_passe"
```

⚠️ **Important :** Ne jamais pousser le fichier `secrets.toml` sur GitHub.

---

### 5. Lancer le dashboard

```bash
streamlit run app.py
```

Ouvrez ensuite votre navigateur à l’adresse :
👉 http://localhost:8501

---

## 📦 Contenu du fichier requirements.txt

```txt
streamlit>=1.32.0
pandas
plotly
psycopg2-binary
SQLAlchemy
```

---

## 🔧 Améliorations futures

* Système d’authentification avec la table utilisateur

* Formulaire d’ajout et de modification d’incidents

* Version multi-page :

  * Accueil
  * Analyse par cause
  * Analyse par aéronef
  * Rapports

* Export des données filtrées (CSV et Excel)

* Graphiques avancés et tableau de bord analytique plus poussé

* Déploiement en production (Docker, Streamlit Cloud, serveur interne, etc.)

---

## 👤 Auteur

**Brehima Sangare**
Abidjan, Côte d'Ivoire

---

## 📄 Licence

Ce projet est sous licence **MIT**.

---

Merci d'utiliser ce Dashboard Incidents Aéronautiques !
Pour toute suggestion ou amélioration, n’hésitez pas à contribuer.

📅 Dernière mise à jour : Mars 2026
