# Automated Python Job Scraper & Report Generator

## 📌 Project Overview

This project is a Python-based automation tool that **scrapes job listings from the web**, processes and cleans the extracted data, and generates **professional CSV and Excel reports** automatically.

The goal of this project is to demonstrate real-world Python skills such as **web scraping, data processing, automation, and report generation**

---

## 🚀 Features

* Scrapes job listings from a public website
* Extracts key information:

  * Job Title
  * Company Name
  * Location
  * Application Link
* Cleans and structures the data
* Generates automated reports in:

  * CSV format
  * Excel (.xlsx) format
* Timestamped output files for easy tracking
* Clean, modular, and readable code

## 📷 Screenshots

**Terminal Output:**  
![Terminal Output](screenshots/terminal.jpg)

**Excel Report Preview:**  
![Excel Report](screenshots/excel.jpg)

---

## 🛠 Technologies Used

* **Python 3.10+**
* **Requests** – for HTTP requests
* **BeautifulSoup (bs4)** – for HTML parsing
* **Pandas** – for data processing and report generation
* **OpenPyXL** – for Excel file creation

---

## 📂 Project Structure

```
job_scraper/
│
├── scraper.py          # Main Python script
├── requirements.txt   # Project dependencies
├── output/             # Generated reports (CSV & Excel)
└── README.md           # Project documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/job_scraper.git
cd job_scraper
```

### 2️⃣ Create & Activate Virtual Environment (Recommended)

```bash
python -m venv venv
```

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run the Project

Make sure the `output` folder exists:

```bash
mkdir output
```

Run the scraper:

```bash
python scraper.py
```

---

## 📊 Output

After successful execution, the script generates:

* A **CSV report**
* An **Excel report**

Example output:

```
output/
├── python_jobs_2026-01-18_10-05-08.csv
├── python_jobs_2026-01-18_10-05-08.xlsx
```

Each file contains structured job listing data ready for analysis or sharing.

---

## 🧠 What This Project Demonstrates

* Real-world web scraping techniques
* Handling HTML structure changes gracefully
* Data cleaning and transformation
* Automation and report generation
* Debugging and dependency management

---

## 🔮 Possible Enhancements

* Keyword-based job filtering (e.g., Python, Django, FastAPI)
* PDF report generation
* Email automation for reports
* Scheduling (daily/weekly scraping)
* Logging and error tracking
* Command-line interface (CLI)

---

## 👨‍💻 Author

**Asefa Negash**
Python Developer

---

## 📄 License

This project is for educational purposes. You are free to modify and extend it.

---

⭐ *If you find this project useful, feel free to star the repository!*
