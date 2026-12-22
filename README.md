# Nigeria Agricultural Data Analysis

## Project Overview
This project explores agricultural production across Nigeria's 36 states and the Federal Capital Territory (FCT) using Python and data analytics techniques.
The project aims to examine agricultural production patterns, harvested areas, crop yields, and estimated farmgate prices across different states, crops, and years.

**Important:** The dataset used in this project is synthetic (simulated). It is created for learning and analytical practice and does not represent official Nigerian agricultural statistics. Findings should not be treated as actual agricultural facts about Nigeria.

## Dataset Description
The dataset contains:
- **4,440 records**
- **Time period:** 2015–2024
- **Geographical coverage:** 36 Nigerian states and the FCT
- **Crop categories:** 12 crops

### Dataset Columns
| Column | Description |
|---|---|
| year | Year of agricultural production |
| state | Nigerian state or FCT |
| crop | Crop type |
| area_harvested_ha | Area harvested in hectares |
| production_tonnes | Agricultural production in tonnes |
| yield_tonnes_per_ha | Crop yield per hectare |
| estimated_farmgate_price_ngn_per_tonne | Estimated farmgate price in naira per tonne |
| data_status | Indicates whether the data is simulated |

All records are marked `SIMULATED_NOT_OFFICIAL_STATISTICS`.

## Project Objectives
1. Explore agricultural production patterns across Nigerian states.
2. Compare production levels among different crops.
3. Examine changes in production and yield over time.
4. Identify patterns and relationships in the dataset.
5. Develop data-driven recommendations based on the analysis.

## Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- SQLite and SQL
- Tableau

## Repository Structure
```text
Nigeria-Agricultural-Data-Analysis/
│
├── README.md
├── requirements.txt
└── utils.py
```

## Project Setup

### 1. Clone the repository
```bash
git clone https://github.com/Pascal490-dev/Nigeria-Agricultural-Data-Analysis.git
```

### 2. Navigate into the project folder
```bash
cd Nigeria-Agricultural-Data-Analysis
```

### 3. Create a virtual environment

For Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
```

For macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install the required libraries
```bash
pip install -r requirements.txt
```

## Utility Functions
The project includes a `utils.py` file containing reusable functions for:

- Loading the dataset.
- Validating the dataset and checking required columns.
- Calculating key agricultural metrics.
- Identifying suspicious records using loops and conditional statements.

## Project Status
This project is being completed as part of a Data Analytics Capstone Project. Analysis, visualisation, SQL querying, statistical testing, and dashboard development will be added as the project progresses.

## Author
**Emediong Titus**
