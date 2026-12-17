# Beauty & Wellness – Data Cleaning and Preprocessing Pipeline

## 📌 Project Overview

This project focuses on developing a structured and reproducible **Data Cleaning and Preprocessing Pipeline** for a Beauty & Wellness dataset as part of the Week 3 task.

The objective is to identify and resolve common data quality issues, handle missing values, detect outliers, standardize inconsistent formats, and prepare structured data for further analysis and machine learning applications.

The project uses Python libraries such as **Pandas, NumPy, and Scikit-learn** to demonstrate practical data preprocessing techniques.

---

## 🎯 Objectives

- Identify data quality issues in raw Beauty & Wellness data.
- Handle missing and inconsistent values.
- Detect and manage duplicate records.
- Identify outliers using the Interquartile Range (IQR) method.
- Standardize categorical and numerical data.
- Normalize numerical features for machine learning.
- Develop a reproducible preprocessing pipeline.
- Prepare clean and structured data for future analysis and modeling.

---

## 📂 Repository Structure

```text
week_3_task/
│
├── Week_3_Data_Cleaning_Report.docx
│
├── beauty_wellness_raw.csv
├── beauty_wellness_cleaned.csv
├── data_dictionary.csv
│
├── preprocessing_pipeline.py
├── preprocessing_flowchart.png
│
├── requirements.txt
└── README.md
```

---

## 📊 Dataset Description

The project uses a synthetic Beauty & Wellness transaction dataset containing customer information and product purchase details.

### Dataset Attributes

| Column | Description |
|---|---|
| transaction_id | Unique transaction identifier |
| customer_id | Customer identifier |
| age | Customer age |
| gender | Customer gender category |
| skin_type | Customer skin type |
| product_category | Purchased product category |
| product_rating | Product rating (1–5) |
| price_inr | Product price in INR |
| skin_concern | Customer-reported skin concern |
| purchase_date | Transaction date |
| city | Customer city |

**Note:** The dataset is synthetically generated for educational and demonstration purposes.

---

## ⚙️ Data Cleaning and Preprocessing Workflow

The pipeline follows these major steps:

1. **Data Loading:** Import raw CSV data using Pandas.
2. **Data Inspection:** Examine data types, missing values, duplicate records, and statistical summaries.
3. **Duplicate Removal:** Identify and remove exact duplicate records.
4. **Data Standardization:** Normalize categorical values, remove unnecessary whitespace, and standardize date formats.
5. **Missing Value Handling:** Apply median imputation to selected numerical columns and use an `Unknown` category for selected categorical attributes.
6. **Data Validation:** Identify invalid ages, ratings, and prices using predefined domain rules.
7. **Outlier Detection:** Apply the IQR method to identify unusual price values.
8. **Data Transformation:** Prepare numerical and categorical features for further analysis.
9. **Validation:** Verify the cleaned dataset against predefined quality checks.
10. **Data Export:** Save the final cleaned dataset as a CSV file.

---

## 🛠️ Technologies and Libraries

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations and missing-value handling |
| Matplotlib | Data visualization |
| Scikit-learn | Feature scaling and preprocessing |
| CSV | Dataset storage |

---

## 🚀 Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/ganesh66071/week_3_task.git
```

### 2. Navigate to the Project Directory

```bash
cd week_3_task
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Execute the Preprocessing Pipeline

```bash
python preprocessing_pipeline.py
```

### 5. View the Output

After successful execution, the pipeline generates:

- `beauty_wellness_cleaned.csv` – Cleaned dataset.
- `cleaning_log.txt` – Execution log containing cleaning operations and validation details.

---

## 📈 Expected Outcomes

The preprocessing pipeline aims to produce:

- A structured dataset with standardized values.
- Reduced duplication and inconsistent records.
- Appropriate handling of missing values.
- Identification of unusual numerical observations.
- Validated numerical and categorical attributes.
- A reproducible foundation for data analysis and machine learning.

---

## 📄 Project Deliverables

| Deliverable | Description |
|---|---|
| DOCX Report | Detailed documentation of the preprocessing methodology |
| Raw Dataset | Dataset containing intentionally introduced quality issues |
| Cleaned Dataset | Processed dataset after applying cleaning operations |
| Python Script | Executable preprocessing pipeline |
| Flowchart | Visual representation of the preprocessing workflow |
| Data Dictionary | Dataset attributes and validation rules |
| Requirements | Python dependencies |

---

## 🔍 Reproducibility

The preprocessing workflow is implemented as a Python script to ensure that the cleaning process can be repeated.

Cleaning operations, validation checks, and execution details are recorded through Python logging.

The original raw dataset is retained separately to preserve data integrity and allow comparison with the cleaned output.

---

## ⚠️ Limitations

- The dataset is synthetic and does not represent actual customer transactions.
- Domain validation thresholds are illustrative and should be reviewed before applying the pipeline to real-world data.
- Median imputation is used for demonstration; production applications may require different missing-value strategies.
- Statistical outliers are flagged for investigation rather than automatically removed.

---

## 👨‍💻 Author

**Ganesh B**

GitHub: [@ganesh66071](https://github.com/ganesh66071)

---

## 📌 Conclusion

This project demonstrates a systematic approach to data cleaning and preprocessing in the Beauty & Wellness domain.

By combining data validation, missing-value handling, duplicate removal, outlier detection, standardization, and reproducible Python workflows, the project establishes a reliable foundation for further data analysis and machine learning applications.
