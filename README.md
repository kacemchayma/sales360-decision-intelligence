<div align="center">

# Sales Intelligence 360°

### From Predictive Analytics to Agentic Decision Intelligence

**Beyond the Dashboard. Into Intelligence.**

An end-to-end e-commerce decision-support application combining statistical learning, predictive ML, prescriptive analytics and an LLM-powered Sales Copilot.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/ML-scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Analytics-3F4F75?logo=plotly&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-Tool%20Calling-F55036)
![LLM](https://img.shields.io/badge/LLM-GPT--OSS--120B-059669)

**9,999 sales records · 1,361 products · 5 analytical tools · 4 analytics pillars**

[Overview](#overview) · [My Contributions](#my-contributions) · [Showcase](#product-showcase) · [Architecture](#architecture) · [AI Copilot](#ai-sales-copilot) · [Results](#key-results) · [Quick Start](#quick-start)

*Python computes. AI explains. Humans decide.*

</div>

---

## Overview

Sales Intelligence 360° is an end-to-end analytical application designed to support e-commerce catalog management. It combines statistical learning, predictive machine learning, rule-based commercial recommendations and an LLM-powered analytical assistant in a unified Streamlit dashboard.

Developed as a collaborative Master 2 Computer Science project at Université de Lorraine.

The central business question is: **Which products should we protect, investigate, develop or monitor?**

| Analytics pillar | Business objective | Methods |
|---|---|---|
| Descriptive | Understand sales performance and revenue concentration | EDA, KPIs, ABC analysis |
| Diagnostic | Identify product profiles and atypical behavior | PCA, K-Means, IQR, Isolation Forest |
| Predictive | Estimate whether products will be sold again | Logistic Regression, Random Forest, Gradient Boosting |
| Prescriptive | Prioritize commercial actions | ABC segmentation, value and sales regularity, interactive weighting |
| Agentic AI | Explore analytical evidence in natural language | GPT-OSS-120B, Groq API, Tool Calling |

## My Contributions

**Chaïma Kacem — Prescriptive Analytics, Dashboard Development & AI Integration**

Within this collaborative Master's project, my responsibilities focused on turning analytical outputs into an interactive decision-support application:

- Commercial prioritization and prescriptive analysis using ABC segmentation, product value and sales regularity.
- Streamlit/Plotly dashboard integrating the four analytics pillars and interactive strategic exploration.
- Groq-powered Sales Copilot integration using GPT-OSS-120B and controlled Python Tool Calling for natural-language analytics.

Primary contribution areas: [`notebooks/05b_prescription.ipynb`](notebooks/05b_prescription.ipynb) and [`app/`](app/).

The statistical and predictive experiments documented in this README are collective project results; individual responsibilities are credited below.

## Product Showcase

### Decision Intelligence Cockpit

A unified entry point for exploring commercial performance, analytical insights, predictive results and strategic priorities.

<img width="900" alt="Decision Intelligence Cockpit" src="https://github.com/user-attachments/assets/304d05d7-6848-4670-a27b-9f9dac59729f" />

### 01 — Performance | Descriptive Analytics

Explore sales volumes, observed net revenue, customer sectors and commercial concentration.

<img width="900" alt="Sales Performance and KPIs" src="https://github.com/user-attachments/assets/e2d5da21-7a58-4748-8367-fdc42ca8037b" />

### 02 — Insights | Diagnostic Analytics

Explore PCA projections, K-Means segmentation and anomaly detection to understand product profiles.

<img width="900" alt="PCA, Clustering and Anomaly Detection" src="https://github.com/user-attachments/assets/31d8d8b1-2e69-41e6-8a8f-98461b2ab00b" />

### 03 — Forecast | Predictive Analytics

Compare product resale predictions, evaluation metrics and the recent-sale baseline. This is resale classification, not long-term revenue forecasting.

<img width="900" alt="Predictive Model Evaluation" src="https://github.com/user-attachments/assets/9a718cca-5006-45cb-93c6-79488c054a9e" />

### 04 — Strategy Lab | Prescriptive Analytics

Explore product-level commercial priorities with interactive indicators and weighting controls.

<img width="900" alt="Strategy Lab and Product Prioritization" src="https://github.com/user-attachments/assets/cb6f8311-8fdd-4d30-af03-02959565260a" />

### AI Sales Copilot | Natural-Language Analytics

Ask questions about products, clusters and commercial priorities using an LLM connected to controlled Python analytical functions.

<img width="900" alt="AI Sales Copilot powered by Groq" src="https://github.com/user-attachments/assets/8f550658-6efc-419a-8ea6-605b08f83289" />

## Architecture

```mermaid
flowchart TD
    A[Raw e-commerce sales CSV] --> B[Cleaning and product feature engineering]
    B --> C[EDA and KPIs]
    B --> D[PCA]
    D --> E[K-Means and anomaly detection]
    B --> F[Resale classification and backtesting]
    B --> G[ABC and commercial prioritization]
    E --> G
    C --> H[Processed analytical CSVs]
    E --> H
    F --> H
    G --> H
    H --> I[Streamlit and Plotly dashboard]
    H --> J[Controlled Python analytical tools]
    K[User question] --> L[Groq / GPT-OSS-120B]
    L -->|Tool calls| J
    J -->|Structured evidence| L
    L --> M[Contextual response in French]
    M --> I
```

The diagram is a logical overview of the documented pipeline. Notebooks produce reusable CSV artifacts; the dashboard and analytical tools consume those artifacts. The LLM interprets retrieved evidence rather than replacing statistical calculations or trained models.

## Analytical Pipeline

### Descriptive and diagnostic intelligence

- Product-level feature engineering and exploratory data analysis.
- Principal Component Analysis (PCA) for dimensionality reduction.
- K-Means clustering with silhouette evaluation and comparison of alternative feature sets using Adjusted Rand Index (ARI).
- Anomaly detection using the intersection of IQR and Isolation Forest results.

### Predictive intelligence

- Binary classification of future product resale.
- Logistic Regression, Random Forest and Gradient Boosting experiments.
- Comparison against a recent-sale heuristic and evaluation using backtesting and ROC-AUC.
- Exported predictions, variable importance and discount diagnostics.

### Prescriptive intelligence

ABC segmentation and product value/regularity indicators support four commercial action categories. These are decision-support heuristics, not an optimized profit policy.

| Action | Products | Decision-support intent |
|---|---:|---|
| Protect | 464 | Review how to maintain important products |
| Investigate | 216 | Examine products requiring further analysis |
| Develop | 51 | Explore potential commercial opportunities |
| Monitor | 630 | Track performance before taking action |
| **Total** | **1,361** | |

## AI Sales Copilot

The optional conversational assistant uses GPT-OSS-120B through the Groq API. Tool Calling connects the model to five specialized Python functions that read the analytical outputs.

| Tool | Purpose |
|---|---|
| `rechercher_article` | Retrieve product-level analytical information |
| `comparer_articles` | Compare products |
| `analyser_cluster` | Explore a product cluster |
| `top_articles_prioritaires` | Retrieve commercial priorities |
| `vue_globale` | Retrieve an overall analytical summary |

```mermaid
sequenceDiagram
    participant U as User
    participant S as Streamlit
    participant L as Groq LLM
    participant P as Python tools
    participant D as Processed CSVs
    U->>S: Ask a business question
    S->>L: Request with available tools
    L->>P: Select analytical function
    P->>D: Read analytical evidence
    D-->>P: Return data
    P-->>L: Structured tool result
    L-->>S: Contextual explanation
    S-->>U: Display answer
```

Example questions:

- Which products should receive priority and why?
- Compare two products using their commercial indicators.
- What distinguishes the high-volume product cluster?
- Which products warrant further investigation?

The assistant responds in French. It requires a personal Groq API key and a model available to the user's account. The dashboard remains usable without the assistant. LLM-generated explanations should be checked against the underlying results.

## Key Results

| Experiment | Observed result |
|---|---|
| Dataset | 9,999 sales records, 1,361 products, 13 customer sectors |
| PCA | 66.8% explained variance with 2 components; 94.2% with 5 |
| K-Means, 12 variables | 3 clusters: 722 occasional, 561 regular, 78 high-volume products; silhouette 0.348 |
| K-Means, 5 variables | 6 clusters; silhouette 0.401; ARI 0.255 versus initial clustering |
| IQR ∩ Isolation Forest | 16 products accounting for 37.3% of observed net sales amount |
| Logistic Regression | Mean ROC-AUC 0.699 versus 0.679 for the recent-sale baseline |
| ABC segmentation | 158 class-A products account for 80.07% of observed net sales amount |
| Prescriptive analytics | Commercial action categories assigned to all 1,361 products |

The predictive result is exploratory because the dataset contains only 12 observed sales dates. The alternative clustering solutions differ substantially; a higher silhouette alone does not establish a superior commercial segmentation. No financial gains from recommendations have been demonstrated.

## Technology Stack

| Layer | Technologies |
|---|---|
| Language and data processing | Python 3.12, Pandas, NumPy |
| Statistical learning | scikit-learn, PCA, K-Means, Isolation Forest |
| Predictive ML | Logistic Regression, Random Forest, Gradient Boosting |
| Visualization | Matplotlib, Plotly, Streamlit |
| Generative AI | Groq API, GPT-OSS-120B, Tool Calling |
| Experimentation and workflow | Jupyter Notebooks, Python pipeline runner, Git, GitHub |

## Repository Structure

```text
data/
├── raw/ventes.csv
└── processed/               # Analytical outputs shared across notebooks
notebooks/
├── 01_cleaning.ipynb
├── 02_EDA.ipynb
├── 03_ACP.ipynb
├── 04_clusters.ipynb
├── 05_prediction.ipynb
└── 05b_prescription.ipynb
src/ventes_lib.py           # Shared data preparation and ABC utilities
app/                        # Streamlit dashboard and AI assistant
run_pipeline.py             # Sequential notebook execution
requirements.txt
```

### Data Flow

| Notebook | Inputs | Outputs in `data/processed/` |
|---|---|---|
| `01_cleaning` | Raw sales CSV | `ventes_propres.csv`, `articles.csv` |
| `02_EDA` | Clean sales, product features | Charts and analysis, no CSV export |
| `03_ACP` | Product features | `acp_articles.csv`, `acp_axes.csv`, `acp_variables.csv` |
| `04_clusters` | Product features, PCA outputs | `clusters.csv` |
| `05_prediction` | Clean sales | `predictions.csv`, `backtest_*.csv`, `importance_variables.csv`, `diagnostic_remise.csv` |
| `05b_prescription` | Clean sales, product features, clusters | `recommandations.csv`, `priorisation_articles_abc.csv` |

Rerun downstream notebooks when their input artifacts change.

## Quick Start

Python 3.12 is recommended. Clone the repository using GitHub's **Code** menu, then open a terminal in the repository root.

```bash
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Run the complete analytical pipeline or a specific notebook:

```bash
python run_pipeline.py
python run_pipeline.py 04
```

Launch the dashboard:

```bash
streamlit run app/app.py
```

If the precomputed CSVs are already available in `data/processed/`, the dashboard can be launched directly without rerunning the notebooks.

### Enable the AI Copilot (optional)

Create a private `.env` file at the repository root:

```dotenv
GROQ_API_KEY=your_personal_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Obtain a key from the [Groq Console](https://console.groq.com/keys). `GROQ_MODEL` is optional; model availability depends on your account. Keep `.env` out of version control and never commit API keys. Avoid sending confidential commercial information to an external API.

## Dataset & Data Quality

The source file `data/raw/ventes.csv` contains semicolon-separated records dated from December 13 to December 31, 2019, with 12 observed sales dates.

| Field | Description |
|---|---|
| `article` | Product identifier |
| `date` | Sale date (day/month/year) |
| `client secteur1` | Customer sector, 13 distinct values |
| `Quantite` | Quantity sold |
| `PU net` | Net unit price |
| `remise` | Discount percentage |

The 3,225 identical rows are retained because no unique order identifier is available to distinguish duplicates from genuine separate sales. The cleaning notebook includes a sensitivity analysis of this decision.

## Limitations

- Only 12 observed sales dates: predictive results do not establish long-term generalization or seasonality.
- No margin, cost or inventory data: commercial priorities do not establish profitability or stock requirements.
- Customer sectors are not individual customer identifiers.
- Prescriptive actions are candidates for human review, not demonstrated financial improvements.
- The LLM is not trained on this sales dataset; it consumes analytical evidence through tools and can generate inaccurate interpretations.

## Project Team & Attribution

Collaborative project — Master 2 Computer Science, Université de Lorraine.

| Contributor | Responsibility |
|---|---|
| Rayan Slimani | Data cleaning, product features and EDA |
| Kerrian Gresnel | Principal Component Analysis |
| Hugo Morlet | K-Means clustering and anomaly detection |
| Merouane Meddad | Product resale prediction |
| Chaïma Kacem | Prescriptive analytics, dashboard and AI assistant |

Original repository: [HugoMrlt/tp-acp-ventes — predictive branch](https://github.com/HugoMrlt/tp-acp-ventes/tree/predictive).

Project documents: [Dataset brief](enonce/Dataset3_ventes.pdf) · [Project framing](enonce/Projet_Ventes_ACP_LLM_Agents_Automatisation.pdf) · [PCA and AHP course](cours/Ch4_AHP_ACP.pdf).

---

<div align="center">

**Sales Intelligence 360° — Beyond the Dashboard. Into Intelligence.**

*See deeper. Think ahead. Decide with clarity.*

</div>
