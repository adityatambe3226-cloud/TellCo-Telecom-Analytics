# TellCo Telecom Analytics

**Telecom Customer Behaviour, Network Experience & Satisfaction Analysis**

**Author:** Aditya Tambe

---

## Project Overview

TellCo Telecom Analytics is an end-to-end data analytics and machine learning project designed to analyse telecom customer behaviour, usage patterns, network performance, and customer satisfaction.

The project transforms raw telecom data into meaningful business insights to support strategic decision-making and potential acquisition evaluation.

## Business Objectives

1. User Overview Analysis
2. User Engagement Analysis
3. User Experience Analysis
4. Customer Satisfaction Analysis
5. Machine Learning and Customer Segmentation
6. Interactive Business Intelligence Dashboard

## Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| Dashboard | Streamlit |
| Development | Jupyter Notebook, Anaconda |
| Testing | Python unittest |
| Version Control | Git, GitHub |


## Project Structure

```text
TellCo_Telecom_Analytics/
│
├── dashboard/
│   ├── app.py
│   └── README.md
│
├── docs/
│   ├── methodology_and_limitations.md
│   ├── project_overview.md
│   └── sql_analysis.md
│
├── src/
│   ├── config.py
│   ├── data_cleaning.py
│   ├── data_loader.py
│   ├── engagement_analysis.py
│   ├── experience_analysis.py
│   ├── satisfaction_analysis.py
│   └── visualization.py
│
├── tests/
├── notebooks/
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Analytical Modules

### 1. User Overview
- Customer and handset distribution
- Top handset manufacturers
- Application usage analysis
- Download and upload traffic analysis

### 2. User Engagement
- Session frequency and duration
- Total data consumption
- Customer engagement segmentation
- K-Means clustering

### 3. User Experience
- TCP retransmission analysis
- Round Trip Time (RTT)
- Average network throughput
- Network experience segmentation

### 4. Customer Satisfaction
- Engagement and experience integration
- Analytical satisfaction score
- Customer segmentation
- Random Forest regression analysis
- Feature importance analysis

## Machine Learning

The project uses:
- K-Means clustering for customer segmentation
- Principal Component Analysis (PCA) for dimensionality reduction
- Random Forest Regression for satisfaction-score prediction

## Interactive Dashboard

A Streamlit dashboard provides five analytical sections:

1. Executive Overview
2. User Overview
3. User Engagement
4. User Experience
5. Customer Satisfaction

### Run the Dashboard

```bash
streamlit run dashboard/app.py
```

Open the local URL displayed in your terminal, usually `http://localhost:8501`.

## Installation

Clone the repository:

```bash
git clone https://github.com/adityatambe3226-cloud/TellCo-Telecom-Analytics.git
cd TellCo_Telecom_Analytics
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install the project:

```bash
pip install -e .
```

## Run Unit Tests

```bash
python -m unittest discover -s tests -v
```

## Documentation

Detailed project methodology and analytical limitations are available in the `docs/` folder.

## Important Limitations

- Customer satisfaction is an analytical proxy derived from engagement and experience indicators, not direct customer survey feedback.
- Network quality indicators may contain missing values and outliers.
- Clustering results depend on feature selection, preprocessing, and model parameters.
- Analytical findings should be interpreted in the context of the available dataset.

## Author

**Aditya Tambe**

---
## Project Presentation

[View / Download TellCo Telecom Analytics Presentation](./TellCo_Telecom_Analytics_Professional_Presentation.pptx)

*TellCo Telecom Analytics — Turning Telecom Data into Business Insights.*
