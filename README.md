# 📊 Infosys Company Intelligence Dashboard

### Stage-X | Space Data Analyst – Practical Assessment

A data-driven company intelligence dashboard designed to collect, extract, organize, and visualize publicly available information about Infosys.

This project demonstrates an end-to-end data analytics workflow, combining web scraping, structured data extraction, data cleaning, database management, and interactive dashboard development.

> **Disclaimer:** This is an independent academic/practical assessment project. It is not affiliated with, endorsed by, or officially associated with Infosys Limited.

---

## ✨ Project Highlights

- 🌐 **Web Scraping:** Collects publicly available information from web pages and PDF documents.
- 🔍 **Structured Data Extraction:** Retrieves company-related information using the Wikidata API and profile links.
- 🧹 **Data Processing:** Cleans, transforms, and organizes collected information into structured datasets.
- 🗄️ **Database Integration:** Stores processed data in SQLite for efficient querying and management.
- 📈 **Data Visualization:** Presents company intelligence through a web-based dashboard.
- ⚙️ **Automation Ready:** Supports automated execution and deployment through GitHub Actions.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Collection | Web Scraping, PDF Text Extraction |
| Data Sources | Public Web Pages, Wikidata API |
| Data Processing | Python |
| Data Storage | CSV, JSON, SQLite |
| Dashboard | HTML, CSS, JavaScript |
| Automation | GitHub Actions |

---

## 📁 Project Structure

```text
Infosys-Company-Intelligence-Dashboard/
│
├── scraper/
│   ├── scrape.py
│   └── collect_structured.py
│
├── pipeline/
│   └── build_dataset.py
│
├── data/
│   ├── raw/
│   ├── scrape_log.json
│   └── auto_extracted.json
│
├── website/
│   ├── index.html
│   └── data.js
│
├── tests/
│   └── test_extractors.py
│
├── .github/
│   └── workflows/
│
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

Follow these instructions to set up and run the project locally.

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate to the project directory:

```bash
cd Infosys-Company-Intelligence-Dashboard
```

### 2. Install Dependencies

Make sure Python is installed on your system.

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 3. Configure Email Header

Before running the web scraper, open:

```text
scraper/scrape.py
```

Locate the `HEADERS` configuration and replace the placeholder email with your own valid email address.

This helps identify your scraper when making requests to external websites.

### 4. Run the Tests

Execute the extractor test suite:

```bash
python tests/test_extractors.py
```

Ensure the tests complete successfully before proceeding.

---

## ⚡ Running the Project

Execute the following scripts in the specified order.

**Step 1 – Web Scraping**

```bash
python scraper/scrape.py
```

Collects publicly available webpage and PDF text and stores the raw outputs in `data/raw/`, along with the scraping log.

**Step 2 – Structured Data Collection**

```bash
python scraper/collect_structured.py
```

Uses the Wikidata API and available profile links to collect structured company information.

The extracted results are saved in:

```text
data/auto_extracted.json
```

**Step 3 – Data Processing and Dataset Generation**

```bash
python pipeline/build_dataset.py
```

Processes and consolidates the collected information into multiple output formats:

- CSV – Structured tabular dataset.
- JSON – Processed data in JSON format.
- SQLite – Database storage.
- JavaScript – Dashboard-ready data in `website/data.js`.

**Step 4 – Launch the Dashboard**

After completing the pipeline, open:

```text
website/index.html
```

Open the file in your preferred web browser to explore the dashboard.

---

## 🔄 Data Processing Workflow

The project follows a structured end-to-end data pipeline:

```text
       Public Data Sources
                │
                ▼
        Web Scraping & PDF
          Text Extraction
                │
                ▼
      Structured Data Collection
          (Wikidata API)
                │
                ▼
          Raw Data Storage
                │
                ▼
       Data Cleaning & Processing
                │
                ▼
       Dataset Generation
                │
       ┌────────┼─────────┐
       ▼        ▼         ▼
      CSV      JSON    SQLite
                │
                ▼
        Dashboard Data (JS)
                │
                ▼
       Company Intelligence
             Dashboard
```

---

## 🌍 GitHub Pages Deployment

The repository includes GitHub Actions workflows to support automated execution and deployment.

To publish the dashboard using GitHub Pages:

1. Push your project to a GitHub repository.
2. Open the repository's **Settings**.
3. Navigate to **Pages**.
4. Under **Build and deployment**, select **GitHub Actions** as the source.
5. Ensure the workflow is configured correctly.
6. Run the deployment workflow.
7. Access your published dashboard using the GitHub Pages URL.

---

## 📌 Important Notes

- Configure your email address in the scraper before executing it.
- Run the scripts in the recommended order to ensure the required data is available.
- Make sure all required dependencies are installed.
- Internet connectivity is required for web scraping and API-based extraction.
- Respect website terms of service, robots.txt policies, and applicable rate limits when collecting public information.
- The dashboard should be rebuilt after updating the underlying datasets.

---

## 🎯 Project Objective

The primary objective of this project is to demonstrate practical data analytics skills through the development of a company intelligence solution.

It brings together data acquisition, extraction, transformation, storage, and visualization into a single workflow, showcasing an end-to-end approach to working with real-world publicly available data.

---

## 👨‍💻 Project Information

**Project:** Infosys Company Intelligence Dashboard  
**Assessment:** Stage-X Space Data Analyst Practical Assessment  
**Project Type:** Data Analytics | Web Scraping | Data Visualization  
**Company Reference:** Infosys Limited

---

⭐ If you find this project useful, feel free to explore the repository and its implementation.

**Built as part of the Stage-X Space Data Analyst Practical Assessment.**
