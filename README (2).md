# Data Analysis with Python: AWCustomers and Income

Data analysis of two datasets using NumPy, Pandas, Matplotlib and Seaborn.

## Objectives
1. Basic operations using NumPy and Pandas
2. Data loading and manipulation
3. Exploratory Data Analysis (EDA)
4. Data preprocessing (missing values, duplicates, outliers)
5. Data visualization

## Datasets

| Dataset | Size | Description |
|---|---|---|
| `AWCustomers.csv` | 18,361 rows, 24 columns | AdventureWorks customer demographics |
| `income.csv` | 7 rows, 2 columns | Names and monthly income, with one extreme value |

## Project files

| File | Contents |
|---|---|
| `AWCustomers_Analysis.ipynb` | Analysis of the customer data |
| `Income_Analysis.ipynb` | Income analysis and outlier handling |
| `AWCustomers_cleaned.csv` | Cleaned customer data |
| `income_cleaned.csv` | Income data without the outlier |
| `requirements.txt` | Python libraries needed |

## Methods

**AWCustomers**
- Removed 6 repeated customer IDs, keeping the latest record (18,355 rows remain)
- Dropped three mostly empty columns and filled blank middle names
- Created `Age` and `AgeGroup` features
- Checked outliers with the IQR method and kept them
- Encoded categories and scaled income

**Income**
- Found no missing values or duplicates (handling is demonstrated on an artificial copy)
- Compared IQR and Z-score outlier detection
- Compared removal, capping and median replacement

## Key findings

**AWCustomers**
- Each occupation has its own income range, with no overlap
- Age has almost no linear relationship with income (correlation 0.03)
- Age is related to home ownership (correlation 0.64)
- The United States has the most customers (42%)

**Income**
- One outlier raises the mean from 6,250 to about 1.43 million
- The median changes only from 6,500 to 7,000
- IQR detects the outlier, but the |Z| > 3 rule does not

## Limitations
- The very regular income bands suggest the customer data is generated
- The income dataset is too small for general conclusions

## How to run
```bash
pip install -r requirements.txt
jupyter notebook
```
Open either notebook and choose **Run All**.
