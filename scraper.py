import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime


URL = "https://realpython.github.io/fake-jobs/"


def fetch_jobs():
    response = requests.get(URL)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    jobs = []

    job_cards = soup.find_all("div", class_="card-content")

    for job in job_cards:
        title = job.find("h2", class_="title").text.strip()
        company = job.find("h3", class_="company").text.strip()
        location = job.find("p", class_="location").text.strip()

        link = job.find("a", string="Apply")["href"]

        jobs.append({
            "Job Title": title,
            "Company": company,
            "Location": location,
            "Job Link": link
        })

    return jobs


def save_reports(data):
    df = pd.DataFrame(data)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    csv_file = f"output/python_jobs_{timestamp}.csv"
    excel_file = f"output/python_jobs_{timestamp}.xlsx"

    df.to_csv(csv_file, index=False)
    df.to_excel(excel_file, index=False)

    print(f"✅ CSV saved: {csv_file}")
    print(f"✅ Excel saved: {excel_file}")


def main():
    print("🔍 Fetching Python jobs...")
    jobs = fetch_jobs()

    if not jobs:
        print("❌ No jobs found.")
        return

    print(f"📄 Found {len(jobs)} jobs")
    save_reports(jobs)
    print("🎉 Done!")


if __name__ == "__main__":
    main()
