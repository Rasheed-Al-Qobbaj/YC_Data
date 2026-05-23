# Y Combinator Startup Dashboard 🚀

An interactive Streamlit dashboard for exploring and visualizing data about Y Combinator startups. This tool allows you to filter and analyze YC companies by batch, industry, funding, and location, providing insights into trends across the YC ecosystem.

## Features

- **Key Metrics Overview**: Track total companies, unique industries, batches represented, and locations.
- **Interactive Visualizations**: Built with Plotly to display:
  - Top 10 Industries
  - Top 20 Keywords from startup descriptions
  - Companies distribution by Batch
  - Funding distribution by Batch
  - Top 15 Locations
- **Advanced Filtering**: Filter the dataset dynamically by Batch, Industry, and Funding Amount using the sidebar.
- **Searchable Company Directory**: A comprehensive data table allowing you to search for specific companies by name, description, or industry.

## Data Sources

The dashboard expects the following local data files to be present in the project directory:
- `yc_companies_enriched.csv`: The main dataset containing YC company details (Name, Batch, Industry, Location, Description, Funding, URL, etc.).
- `top_keywords.json`: A JSON file containing frequency data for top keywords extracted from startup descriptions.

## Requirements

Dependencies are listed in `requirements.txt`:
- `streamlit`
- `pandas`
- `plotly`
- `nltk`

## Setup & Installation

1. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - On **Windows**: `.\venv\Scripts\Activate.ps1` (or `.\venv\Scripts\activate`)
   - On **macOS/Linux**: `source venv/bin/activate`

3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Launch the Streamlit dashboard locally by running the following command in your terminal:

```bash
streamlit run app.py
```

The application will automatically open in your default web browser, typically at `http://localhost:8501`.