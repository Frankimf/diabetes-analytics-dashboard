# Visual Analytics Dashboard for Diabetic Patients Monitoring
### Master's Project — Python + Streamlit

---

## 📁 Project Structure

```
diabetes_dashboard/
├── app.py               ← Main Streamlit dashboard
├── generate_data.py     ← Synthetic dataset generator
├── requirements.txt     ← Python dependencies
└── README.md            ← This file
```

---

## ⚙️ Setup Instructions

### Step 1 — Install Python
Make sure you have Python 3.9+ installed.  
Download: https://www.python.org/downloads/

### Step 2 — Install dependencies
Open your terminal / command prompt and run:

```bash
pip install -r requirements.txt
```

### Step 3 — Run the dashboard

```bash
streamlit run app.py
```

The dashboard will open automatically in your browser at:
`http://localhost:8501`

---

## 📊 Dashboard Features

| Feature | Description |
|---|---|
| **Line Chart** | Blood glucose over time, colour-coded by ADA clinical thresholds | 
| **Bar Chart** | Mean glucose grouped by time of day / day of week / activity |
| **Donut Chart** | Time-in-range breakdown (hypo / normal / hyper %) |
| **Heatmap** | Daily glucose patterns across hours of the day |
| **KPI Cards** | Mean, Std Dev, Min, Max, Hypo%, Hyper% |
| **Date Filter** | Select any custom date range |
| **Activity Filter** | Filter readings by activity type |
| **Raw Data Table** | View and download filtered data as CSV |
| **Hover Tooltips** | Details on demand: glucose, carbs, insulin, activity |
| **Zoom & Pan** | Interactive chart exploration |

---

## 🩸 Dataset Columns

| Column | Description |
|---|---|
| `datetime` | Timestamp of glucose reading |
| `glucose_mgdl` | Blood glucose level (mg/dL) |
| `carbs_g` | Carbohydrate intake (grams) at meal times |
| `insulin_units` | Insulin dosage administered |
| `activity` | Physical activity status |
| `glucose_zone` | ADA classification: Hypoglycaemia / Normoglycaemia / Hyperglycaemia |

---

## 🔴🟢🟠 ADA Glucose Thresholds (2018)

| Zone | Range |
|---|---|
| Hypoglycaemia | < 70 mg/dL |
| Normoglycaemia | 70 – 180 mg/dL |
| Hyperglycaemia | > 180 mg/dL |

---

## 📤 Using Your Own Dataset

Upload a CSV file via the sidebar. The CSV must contain these columns:
- `datetime` (e.g. `2024-01-01 08:00:00`)
- `glucose_mgdl`
- `carbs_g`
- `insulin_units`
- `activity`

---

## 🎓 Academic References

- American Diabetes Association (2018)
- Shneiderman (1996) — Visual Information-Seeking Mantra
- Shenvi et al. (2023) — Best practices in PGHD visualisation
- Ejiba et al. (2024) — Data visualisation in diabetes self-management
