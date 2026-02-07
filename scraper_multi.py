"""
Multi-Country Job Scraper
Scrapes jobs from multiple countries for comparison
"""

import requests
import pandas as pd
from datetime import datetime
import time
from config import Config


def scrape_country_jobs(country, query='python developer', max_results=50):
    """Scrape jobs from a specific country"""

    url = f"{Config.ADZUNA_BASE_URL}/{country}/search/1"

    params = {
        'app_id': Config.ADZUNA_APP_ID,
        'app_key': Config.ADZUNA_APP_KEY,
        'results_per_page': max_results,
        'what': query,
        'content-type': 'application/json'
    }

    print(f"🔍 Searching {country.upper()}...", end=" ")

    try:
        response = requests.get(url, params=params, timeout=15)

        if response.status_code == 200:
            data = response.json()
            jobs = data.get('results', [])
            print(f"✅ {len(jobs)} jobs found!")

            # Add country info to each job
            for job in jobs:
                job['source_country'] = country.upper()

            return jobs
        else:
            print(f"❌ Error {response.status_code}")
            return []

    except Exception as e:
        print(f"❌ {e}")
        return []


def scrape_multiple_countries(countries, query='python developer'):
    """Scrape jobs from multiple countries"""

    all_jobs = []

    print("\n" + "=" * 70)
    print("MULTI-COUNTRY JOB SCRAPER")
    print("=" * 70 + "\n")

    for country in countries:
        jobs = scrape_country_jobs(country, query, max_results=20)
        all_jobs.extend(jobs)
        time.sleep(2)  # Respectful API usage

    return all_jobs


def parse_and_save(jobs, filename='multi_country_jobs.csv'):
    """Parse and save jobs to CSV"""

    if not jobs:
        print("\n❌ No jobs found!")
        return None

    parsed_jobs = []

    for job in jobs:
        # Salary info
        salary_min = job.get('salary_min', 'N/A')
        salary_max = job.get('salary_max', 'N/A')

        if salary_min != 'N/A' and salary_max != 'N/A':
            salary = f"${salary_min:,.0f} - ${salary_max:,.0f}"
        else:
            salary = "Not specified"

        # Location
        location = job.get('location', {})
        location_str = location.get(
            'display_name', 'N/A') if isinstance(location, dict) else 'N/A'

        # Company
        company = job.get('company', {})
        company_name = company.get(
            'display_name', 'N/A') if isinstance(company, dict) else 'N/A'

        parsed_jobs.append({
            'Country': job.get('source_country', 'N/A'),
            'Job Title': job.get('title', 'N/A'),
            'Company': company_name,
            'Location': location_str,
            'Salary': salary,
            'Contract Type': job.get('contract_type', 'N/A'),
            'Category': job.get('category', {}).get('label', 'N/A'),
            'URL': job.get('redirect_url', 'N/A'),
            'Scraped On': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })

    # Save to CSV
    df = pd.DataFrame(parsed_jobs)
    df.to_csv(filename, index=False, encoding='utf-8')

    print("\n" + "=" * 70)
    print(f" {len(df)} jobs saved to {filename}")
    print("=" * 70)
    print(f"\n Jobs by Country:")
    print(df['Country'].value_counts())
    print(f"\n Preview:")
    print(df[['Country', 'Job Title', 'Company', 'Salary']].head(10))

    return df


if __name__ == "__main__":
    countries_to_scrape = [
        'in',  # India
        'us',  # USA
        'gb',  # UK
        'sg',  # Singapore
    ]

    # Scrape
    jobs = scrape_multiple_countries(
        countries=countries_to_scrape,
        query='python developer'
    )

    # Save
    df = parse_and_save(jobs)

    if df is not None:
        print("\n✅ SUCCESS! Multi-country data collected!")
