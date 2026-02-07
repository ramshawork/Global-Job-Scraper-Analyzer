
import requests
import pandas as pd
from datetime import datetime
import time
from config import Config


class JobScraper:
    """Professional job scraper using Adzuna API"""

    def __init__(self, country=None, query=None):
        """
        Initialize scraper

        Args:
            country (str): Country code (us, gb, in, etc.)
            query (str): Search query (e.g., 'python developer')
        """
        self.country = country or Config.DEFAULT_COUNTRY
        self.query = query or Config.DEFAULT_QUERY
        self.app_id = Config.ADZUNA_APP_ID
        self.app_key = Config.ADZUNA_APP_KEY
        self.base_url = Config.ADZUNA_BASE_URL

        print(f"   Scraper initialized:")
        print(f"   Country: {self.country.upper()}")
        print(f"   Query: '{self.query}'")
        print()

    def search_jobs(self, page=1, results_per_page=None):
        """
        Search for jobs using Adzuna API

        Args:
            page (int): Page number (starts from 1)
            results_per_page (int): Number of results per page (max 50)

        Returns:
            list: List of job dictionaries
        """

        if results_per_page is None:
            results_per_page = Config.RESULTS_PER_PAGE

        # API endpoint
        url = f"{self.base_url}/{self.country}/search/{page}"

        # Query parameters
        params = {
            'app_id': self.app_id,
            'app_key': self.app_key,
            'results_per_page': min(results_per_page, 50),  # Max 50
            'what': self.query,
            'content-type': 'application/json'
        }

        print(f" Searching page {page}...")

        try:
            response = requests.get(url, params=params, timeout=15)

            if response.status_code == 200:
                data = response.json()
                jobs = data.get('results', [])
                total_results = data.get('count', 0)

                print(f" Success! Found {len(jobs)} jobs on this page")
                print(f" Total available: {total_results} jobs\n")

                return jobs, total_results

            elif response.status_code == 401:
                print("❌ Authentication failed!")
                print(" Check your API credentials in .env file")
                return [], 0

            elif response.status_code == 429:
                print("⚠️ Rate limit exceeded! Waiting 60 seconds...")
                time.sleep(60)
                return self.search_jobs(page, results_per_page)

            else:
                print(f"❌ API Error: {response.status_code}")
                print(f"Response: {response.text[:200]}")
                return [], 0

        except requests.exceptions.Timeout:
            print("❌ Request timeout - API too slow")
            return [], 0

        except requests.exceptions.ConnectionError:
            print("❌ Connection error - check internet")
            return [], 0

        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return [], 0

    def scrape_multiple_pages(self, num_pages=1):
        """
        Scrape multiple pages of results

        Args:
            num_pages (int): Number of pages to scrape

        Returns:
            list: Combined list of all jobs
        """

        all_jobs = []

        print("=" * 70)
        print(" STARTING JOB SCRAPING")
        print("=" * 70 + "\n")

        for page in range(1, num_pages + 1):
            jobs, total = self.search_jobs(page)

            if not jobs:
                print(f"⚠️ No more jobs found on page {page}")
                break

            all_jobs.extend(jobs)

            # Respectful API usage - wait between requests
            if page < num_pages:
                print(" Waiting 2 seconds before next page...\n")
                time.sleep(2)

        print("=" * 70)
        print(f" SCRAPING COMPLETE: {len(all_jobs)} total jobs collected")
        print("=" * 70 + "\n")

        return all_jobs

    def parse_jobs(self, jobs):
        """
        Parse raw job data into structured format

        Args:
            jobs (list): Raw job data from API

        Returns:
            list: Cleaned job dictionaries
        """

        parsed_jobs = []

        print(" Parsing job data...\n")

        for idx, job in enumerate(jobs, 1):
            try:
                # Extract salary info
                salary_min = job.get('salary_min', 'N/A')
                salary_max = job.get('salary_max', 'N/A')

                if salary_min != 'N/A' and salary_max != 'N/A':
                    salary = f"${salary_min:,.0f} - ${salary_max:,.0f}"
                elif salary_min != 'N/A':
                    salary = f"${salary_min:,.0f}+"
                else:
                    salary = "Not specified"

                # Location info
                location = job.get('location', {})
                location_str = location.get(
                    'display_name', 'N/A') if isinstance(location, dict) else str(location)

                # Company info
                company = job.get('company', {})
                company_name = company.get(
                    'display_name', 'N/A') if isinstance(company, dict) else str(company)

                # Parse job data
                job_data = {
                    'Job Title': job.get('title', 'N/A'),
                    'Company': company_name,
                    'Location': location_str,
                    'Description': job.get('description', 'N/A')[:300] + '...',
                    'Salary': salary,
                    'Contract Type': job.get('contract_type', 'N/A'),
                    'Contract Time': job.get('contract_time', 'N/A'),
                    'Category': job.get('category', {}).get('label', 'N/A'),
                    'URL': job.get('redirect_url', 'N/A'),
                    'Created Date': job.get('created', 'N/A'),
                    'Scraped On': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }

                parsed_jobs.append(job_data)

                # Show progress every 10 jobs
                if idx % 10 == 0:
                    print(f"   Parsed {idx}/{len(jobs)} jobs...")

            except Exception as e:
                print(f"⚠️ Error parsing job {idx}: {e}")
                continue

        print(f" Successfully parsed {len(parsed_jobs)} jobs\n")

        return parsed_jobs

    def save_to_csv(self, jobs, filename='jobs_data.csv'):
        """
        Save jobs to CSV file

        Args:
            jobs (list): List of job dictionaries
            filename (str): Output filename

        Returns:
            pandas.DataFrame: Jobs DataFrame
        """

        if not jobs:
            print("❌ No jobs to save!")
            return None

        df = pd.DataFrame(jobs)
        df.to_csv(filename, index=False, encoding='utf-8')

        print("=" * 70)
        print(f" DATA SAVED SUCCESSFULLY")
        print("=" * 70)
        print(f" File: {filename}")
        print(f" Total Jobs: {len(df)}")
        print(f" Unique Companies: {df['Company'].nunique()}")
        print(f" Unique Locations: {df['Location'].nunique()}")
        print(f" Columns: {', '.join(df.columns[:5])}...\n")

        return df

    def run(self, num_pages=1, output_file='jobs_data.csv'):
        """
        Complete scraping workflow

        Args:
            num_pages (int): Number of pages to scrape
            output_file (str): Output CSV filename

        Returns:
            pandas.DataFrame: Jobs DataFrame
        """

        # Step 1: Scrape jobs
        raw_jobs = self.scrape_multiple_pages(num_pages)

        if not raw_jobs:
            print(" No jobs found! Check your search parameters.")
            return None

        # Step 2: Parse jobs
        parsed_jobs = self.parse_jobs(raw_jobs)

        # Step 3: Save to CSV
        df = self.save_to_csv(parsed_jobs, output_file)

        # Step 4: Preview
        if df is not None:
            print("=" * 70)
            print(" PREVIEW (First 5 Jobs)")
            print("=" * 70)
            print(df[['Job Title', 'Company', 'Location', 'Salary']].head())
            print()

        return df


# Main execution
if __name__ == "__main__":
    print("\n" + "=" * 70)
    print(" JOB SCRAPER - ADZUNA API")
    print("=" * 70 + "\n")

    try:
        # Validate configuration
        Config.validate()

        # Create scraper instance
        scraper = JobScraper(
        country='us',            
        query='python developer'
)

        # Run scraper (2 pages = ~100 jobs)
        df = scraper.run(num_pages=2, output_file='jobs_data.csv')

        if df is not None:
            print("=" * 70)
            print(" SUCCESS! Ab analyzer.py run kar sakte ho!")
            print("=" * 70 + "\n")

    except ValueError as e:
        print(f"\n{e}\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
