## 🚧 Project Status

This project is currently under active development and is not yet complete.

New features, improvements, and refinements are being added continuously as part of my learning journey in Data Analytics, Data Science, Machine Learning, and AI Engineering.

The current version represents an ongoing work-in-progress, and the architecture, functionality, and documentation may evolve over time.

Feedback, suggestions, and contributions are always welcome.

# SwissLegal Intelligence Lab

SwissLegal Intelligence Lab is a fully self-contained, educational Python project that demonstrates a complete data science and natural language processing (NLP) workflow applied to Swiss Federal Supreme Court decisions. The repository is designed as a GitHub-ready portfolio piece that walks through a practical end-to-end case: from data ingestion to explainable AI and an interactive Streamlit dashboard.

## Key Goals

- Provide a reproducible, well-documented end-to-end legal data science pipeline.
- Demonstrate practical skills across data engineering, NLP, machine learning, and explainability.
- Offer clear, runnable content (scripts, modules, and notebooks) suitable for learning and portfolio presentation.

## Highlights

- Synthetic dataset generator and a CSV dataset under `data/raw/` for reproducible experimentation.
- Modular Python package in `src/` containing data loading, preprocessing, feature engineering, modeling, and explainability utilities.
- Interactive Streamlit dashboard in `app/` that mirrors the 18-phase workflow and lets users step through the analysis.
- A collection of Jupyter notebooks in `notebooks/` that document the reasoning and code for each project phase.
- Unit tests in `tests/` to validate core data and pipeline functions.

## Repository Layout

- `app/` — Streamlit application and page modules.
- `api/` — Small FastAPI example endpoints (optional).
- `data/`
  - `raw/` — original or synthetic CSVs.
  - `database/` — SQLite database file(s).
- `notebooks/` — Jupyter notebooks for ingestion, EDA, feature engineering, modeling, and explainability.
- `src/` — Python package modules (data_loader, preprocessing, feature_engineering, models, explainability, etc.).
- `models/` — Serialized model artifacts and vectorizers.
- `reports/` — exported figures, dashboards screenshots, and written reports.
- `tests/` — pytest test suite.
- `requirements.txt` — pinned Python dependencies for reproducibility.

## Quickstart (Development)

1. Create a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1    # PowerShell
# or use: .\.venv\Scripts\activate.bat  # cmd.exe
```

2. Install dependencies inside the virtual environment:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

3. (Optional) Create environment variables file from the example:

```powershell
copy .env.example .env
# then edit .env as needed
```

4. Run unit tests to confirm the environment is ready:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

5. Run the Streamlit dashboard locally:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app\streamlit_app.py
# or
streamlit run app/streamlit_app.py
```

Open `http://localhost:8501` in your browser to view the dashboard.

Notes about running: keep the terminal open while Streamlit runs; to run the app detached on Windows you can use `Start-Process`.

## Notebooks

The `notebooks/` folder contains staged notebooks that cover:

- `02_data_ingestion_sql.ipynb` — loading CSV into SQLite and SQL-based ingestion.
- `03_data_understanding.ipynb` — dataset schema, distributions, and light profiling.
- `04_data_quality_check.ipynb` — missing values, duplicates, and quality metrics.
- `06_exploratory_data_analysis.ipynb` — visual analysis (counts, trends, top categories).
- `07_text_analysis.ipynb` — text cleaning, tokenization, TF-IDF exploration.
- `08_feature_engineering.ipynb` — vectorizers, embeddings, and feature pipelines.
- `09_statistical_analysis.ipynb` — correlations, hypothesis checks, and summary stats.
- `10_machine_learning_models.ipynb` — classical ML training and evaluation.

Each notebook is intended to be runnable from the repository root when the `.venv` interpreter is active.

## Core Modules (`src/`)

- `data_loader.py` — read/write helpers for CSV and SQLite.
- `preprocessing.py` — text cleaning and normalization helpers.
- `feature_engineering.py` — TF-IDF, BOW, and sentence-transformer embedding helpers.
- `train_ml_models.py` — training pipelines for classical models and utilities to persist models.
- `database.py` and `config.py` — DB engine helpers and configuration constants.

Refer to inline docstrings in `src/` for usage examples.

## Testing

Run the test suite with:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

The tests exercise the core data-loading and basic preprocessing routines and are intended to be lightweight so they can run quickly in CI.

## Deployment & Production Notes

- The Streamlit app is intended for demonstration and portfolio purposes. For production, consider containerization (Docker), adding a proper ASGI server, and securing any exposed endpoints.
- Large models (transformers/torch) are included for experimentation. For a production service, offload heavy model inference to a separate service or use model quantization.

## Contributing

Contributions are welcome. If you plan to extend the project, please:

1. Fork the repository and create a feature branch.
2. Run and add tests for new functionality under `tests/`.
3. Open a pull request with a clear description of changes.

## License & Attribution

This repository is provided for educational purposes. Check the `LICENSE` file (if included) for terms. Do not publish or distribute any real confidential court data — this project uses synthetic or public data only.

## Contact

If you have questions or want to collaborate, open an issue or contact the maintainer via the GitHub profile associated with this repository.

---

This README was rewritten to provide a clear, English-first description of the project, usage, and development workflow suitable for a GitHub portfolio audience.
