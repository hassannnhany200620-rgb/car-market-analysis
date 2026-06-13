# 🚘 Used Car Market Analytics & Price Predictor

A comprehensive, end-to-end Data Science and Business Intelligence project. This project fetches real-world automotive market data, performs advanced data cleaning and preprocessing using Python (Pandas), and delivers an interactive business dashboard using Power BI to uncover hidden market trends.

---

## 📊 Interactive Dashboard Preview
Here is the interactive Power BI dashboard created from the cleaned dataset, analyzing the relationship between vehicle performance and market price:

![Power BI Dashboard](dashboard_preview.png)

---

## 🛠️ Project Architecture & Pipeline

1. **Data Ingestion:** Automatically fetching real-time car market datasets.
2. **Data Cleaning & Engineering (Python & Pandas):**
   - Filtered out irrelevant features and retained high-impact columns (Manufacturer, Model, Price, Horsepower, Weight, etc.).
   - Handled missing values (`NaN`) and removed duplicate records to ensure data integrity.
   - Exported the refined, structured data into a production-ready Excel format (`cleaned_car_data.xlsx`) using `openpyxl`.
3. **Data Visualization & BI (Power BI):**
   - Developed a Scatter Chart to visualize the strong correlation between **Horsepower** and **Market Price**.
   - Handled historical data mapping (Cars93 dataset) and resolved axis alignment issues for clear business presentation.
   - Implemented cross-filtering to allow business stakeholders to drill down into specific brands interactively.

---

## 💻 Tech Stack Used
* **Language:** Python 3.14
* **Libraries:** Pandas, Openpyxl
* **BI Tool:** Microsoft Power BI Desktop
* **Source Platform:** Kaggle-ready structured data

---

## 📈 Key Insights Discovered
* There is a direct, strong positive correlation between a vehicle's **Horsepower** and its **Market Price**.
* Interactive cross-filtering allows users to immediately isolate manufacturer-specific pricing distributions in real-time, helping businesses optimize pricing strategies.