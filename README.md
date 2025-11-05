# 🩺 A/B Test: Telemedicine App Conversion Rate

**Author**: Dr. Mohamed Ebrahim  
**Domain**: Healthcare / Digital Health / Telemedicine  
**Tools**: Python, Pandas, SciPy, Matplotlib

## 🔍 Objective
Evaluate whether adding a **"Quick Chat with Doctor"** button on the telemedicine app homepage increases the consultation booking rate.

## 📊 Key Results
- **Control group**: 15.0% conversion  
- **Treatment group**: 18.0% conversion  
- **Relative lift**: **+20%**  
- **P-value**: **0.0012** → ✅ **Statistically significant**

## 📁 Files
- `ab_test_analysis.py` — Full analysis script  
- `telemedicine_ab_data.csv` — Simulated dataset  
- `ab_test_results.png` — Visualization  
- `summary.txt` — Key metrics (auto-generated)  
- `requirements.txt` — Dependencies

## ▶️ How to Run
```bash
# 1. Clone or download this repo
# 2. Install dependencies
pip install -r requirements.txt

# 3. Run analysis
python ab_test_analysis.py