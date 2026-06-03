# Customer Segmentation

This project contains a customer segmentation example using the Mall Customers dataset.

Structure:
- `data/`: dataset files and output CSV
- `notebooks/`: Jupyter notebook for clustering analysis
- `src/`: source code modules (future use)
- `dashboard/`: Streamlit dashboard
- `models/`: saved model files (future use)

## Setup

1. Create and activate a Python virtual environment:
   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Place `Mall_Customers.csv` into the `data/` folder.
4. Run the analysis script:
   ```powershell
   venv\Scripts\python.exe run_analysis.py
   ```
5. Open `notebooks/customer_segmentation.ipynb` to explore the step-by-step analysis.
6. To launch the dashboard:
   ```powershell
   venv\Scripts\python.exe -m streamlit run dashboard/app.py
   ```
