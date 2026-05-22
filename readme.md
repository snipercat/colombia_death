# Colombia Death Analysis Dashboard

## 1. Introduction
This web application is designed to process, transform, and visualize complex data structures efficiently. Built with Python and Streamlit, the platform takes data from deaths in Colombia on the year 2019 and will show to the user dynamic visualizations in real time.

## 2. Objective
The primary objective of this application is to explore the capabilities of streamlit, displaying graphs created with plotly using data readed by Pandas.


## 3. Project Structure
The repository is organized following an architectural pattern that decouples the user interface views from the core data assets:

```text
├── vistas/          # UI components and individual page views
│   └── muertes_genero_causa.py # Specific dashboard view for gender and cause analysis
├── datos/           # Local storage for source datasets (Excel/CSV files)
│   └── Anexo1.NoFetal2019_CE_15-03-23.xlsx
├── main.py          # Application entry point and sidebar navigation routing
├── .gitignore       # Git exclusion rules for virtual environments and caches
├── requirements.txt # Python dependency manifest for cloud deployment
└── startup.sh       # Custom startup script configuration for Azure Linux environment
```

## 4. Requirements

To execute this application locally, ensure you have the following Python libraries installed:

* streamlit: Web application framework for data scripts.
* pandas: Data manipulation and structural analysis.
* plotly: Interactive, browser-based graphing library.
* openpyxl: Excel files data reader engine.

## 5. Deployment on Azure App Service

The application is continuously deployed to Azure App Service (Linux) using the following workflow:

1. The source code is hosted and managed via a GitHub repository.
2. An Azure App Service Plan (F1 Free Tier) was provisioned via Azure for Students.
3. Deployment center credentials were linked natively with GitHub to enable GitHub Actions CI/CD.
4. The deployment process utilizes startup.sh to route production traffic through port 8000 to bind seamlessly with the Azure infrastructure.

## 6. Software Used
* Python: Core programming language.
* Streamlit: Frontend user interface framework.
* Plotly: Dynamic chart generation engine.
* Pandas: Data transformation and cleaning pipeline.
* Visual Studio Code: Integrated Development Environment (IDE).
* GitHub: Version control and cloud repository hosting.
* Azure App Service: Production cloud hosting platform.
* Gemini: Google's generative AI which wrote most of the code (and this readme.md) :P

7. Visualizations and Interpretation of Results

_Soon_

