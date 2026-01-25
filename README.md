# 🌍 Global Business Intelligence Pipeline

An advanced **Data Engineering & ETL** solution that transforms raw, unstructured user data into actionable business intelligence. This project goes beyond simple data storage to perform **Geospatial Clustering**, **Text-Based Industry Classification**, and **Operational Optimization**.

## 🚀 Key capabilities

### 1. 🏗️ ETL Architecture
* **Extraction:** Resilient API consumption from `JSONPlaceholder` with auto-retry logic.
* **Transformation:** Complex data cleaning including:
    * **Geospatial Decoding:** Converts raw Lat/Lng into Timezones and Climate Zones.
    * **Text Parsing:** Classifies "Suites" vs "Apts" to determine delivery windows.
    * **NLP-Lite:** Keywords extraction to guess Industry Verticals (e.g., "e-tailer" -> E-Commerce).
* **Loading:** Normalized storage in **SQLite** with a schema optimized for analytics.

### 2. 🧠 Business Intelligence Generated
The `analyze.py` engine derives 6 specific operational insights:

| Category | Insight Derived | Business Impact |
| :--- | :--- | :--- |
| **Corporate Strategy** | Identified the **"Romaguera" Conglomerate** (2 subsidiaries). | Enables unified **Key Account Management** strategies. |
| **Logistics Risk** | Flagged **20%** of clients in **Polar/Remote** zones. | Prevents shipping failures by routing to specialized Cold Chain partners. |
| **Last-Mile** | Segmented **30% Residential** vs **70% Commercial**. | Optimizes delivery slots: **9-5 PM** for Offices, **Evenings** for Homes. |
| **Route Opt** | Discovered **2 Geographic Clusters** (Pacific Ocean & Indian Ocean). | Suggests hub-and-spoke distribution to reduce inter-node travel distance. |
| **Industry Vertical** | Classified **Software Dev** vs **E-Commerce** clients. | Allows for industry-specific marketing campaigns. |
| **Staffing** | Mapped users to **GMT-11, GMT+5, GMT-8**. | Recommends a **"Follow the Sun"** support model (Asia + US West Coast teams). |

## 🛠️ Tech Stack

* **Python 3.11**
* **Pandas** (Vectorized Data Processing)
* **SQLite3** (Relational Database)
* **Haversine Formula** (Trigonometric Distance Calculation)
* **Regex** (Pattern Matching)

## 📂 Project Structure

```text
├── extract.py    # API Interface (Extract)
├── transform.py  # Logic Core (Transform & Enrich)
├── load.py       # Database Management (Load)
├── analyze.py    # BI Engine (SQL + Python Math)
├── user_data.db  # Generated Database
└── pipeline.log  # Audit Trail
```




## 🏃‍♂️ How to Run
### Install Requirements:

### **Bash**
```
pip install requests pandas
```



### Execute Pipeline:

### **Bash**
### 1. Fetch & Clean Data
```
python load.py  
```

### 2. Generate BI Report
```
python analyze.py
```


##
 
<p align="center">
<strong>
Assignment Submission by Priyanshu Negi
</strong
></p>