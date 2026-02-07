
import pandas as pd
from collections import Counter
import re


class JobAnalyzer:
    """Professional job data analyzer"""

    def __init__(self, filename='jobs_data.csv'):
        """
        Initialize analyzer

        Args:
            filename (str): CSV file to analyze
        """
        self.filename = filename
        self.df = None

    def load_data(self):
        """Load CSV file into DataFrame"""

        try:
            self.df = pd.read_csv(self.filename)
            print(f" Data loaded: {len(self.df)} jobs\n")
            return True

        except FileNotFoundError:
            print(f"❌ File not found: {self.filename}")
            print(" Run scraper.py first to generate data!\n")
            return False

        except Exception as e:
            print(f"❌ Error loading data: {e}\n")
            return False

    def show_overview(self):
        """Display dataset overview"""

        print("=" * 70)
        print(" DATASET OVERVIEW")
        print("=" * 70)
        print(f"Total Jobs: {len(self.df)}")
        print(f"Unique Companies: {self.df['Company'].nunique()}")
        print(f"Unique Locations: {self.df['Location'].nunique()}")
        print(
            f"Date Range: {self.df['Created Date'].min()} to {self.df['Created Date'].max()}")
        print(f"Data Columns: {', '.join(self.df.columns[:6])}...")
        print()

    def analyze_top_companies(self, top_n=10):
        """Analyze top hiring companies"""

        print("=" * 70)
        print(f" TOP {top_n} COMPANIES HIRING")
        print("=" * 70)

        company_counts = self.df['Company'].value_counts().head(top_n)

        for rank, (company, count) in enumerate(company_counts.items(), 1):
            percentage = (count / len(self.df)) * 100
            bar = "█" * int(percentage)
            print(
                f"{rank:2d}. {company[:40]:<40} {count:3d} jobs ({percentage:5.1f}%) {bar}")

        print()

    def analyze_top_locations(self, top_n=10):
        """Analyze top job locations"""

        print("=" * 70)
        print(f"📍 TOP {top_n} LOCATIONS")
        print("=" * 70)

        location_counts = self.df['Location'].value_counts().head(top_n)

        for rank, (location, count) in enumerate(location_counts.items(), 1):
            percentage = (count / len(self.df)) * 100
            bar = "█" * int(percentage)
            print(
                f"{rank:2d}. {location[:40]:<40} {count:3d} jobs ({percentage:5.1f}%) {bar}")

        print()

    def analyze_contract_types(self):
        """Analyze contract type distribution"""

        print("=" * 70)
        print(" CONTRACT TYPE DISTRIBUTION")
        print("=" * 70)

        contract_counts = self.df['Contract Type'].value_counts()

        for contract_type, count in contract_counts.items():
            percentage = (count / len(self.df)) * 100
            bar = "█" * int(percentage / 2)
            print(f"{contract_type:<20} {count:3d} jobs ({percentage:5.1f}%) {bar}")

        print()

    def analyze_salary_insights(self):
        """Analyze salary information"""

        print("=" * 70)
        print(" SALARY INSIGHTS")
        print("=" * 70)

        # Count jobs with salary info
        with_salary = self.df[self.df['Salary'] != 'Not specified']
        without_salary = self.df[self.df['Salary'] == 'Not specified']

        total = len(self.df)
        with_pct = (len(with_salary) / total) * 100
        without_pct = (len(without_salary) / total) * 100

        print(
            f"Jobs with salary info:    {len(with_salary):3d} ({with_pct:5.1f}%)")
        print(
            f"Jobs without salary info: {len(without_salary):3d} ({without_pct:5.1f}%)")

        if len(with_salary) > 0:
            print(f"\n Sample Salaries:")
            print("-" * 70)
            sample = with_salary[['Job Title', 'Company', 'Salary']].head(10)
            for idx, row in sample.iterrows():
                print(
                    f"  • {row['Job Title'][:35]:<35} | {row['Company'][:20]:<20} | {row['Salary']}")

        print()

    def analyze_job_categories(self):
        """Analyze job categories"""

        print("=" * 70)
        print("  JOB CATEGORIES")
        print("=" * 70)

        category_counts = self.df['Category'].value_counts().head(10)

        for category, count in category_counts.items():
            percentage = (count / len(self.df)) * 100
            bar = "█" * int(percentage)
            print(f"{category:<30} {count:3d} jobs ({percentage:5.1f}%) {bar}")

        print()

    def analyze_keywords_in_titles(self, top_n=15):
        """Analyze most common keywords in job titles"""

        print("=" * 70)
        print(f" TOP {top_n} KEYWORDS IN JOB TITLES")
        print("=" * 70)

        # Combine all titles
        all_titles = ' '.join(self.df['Job Title'].astype(str).values)

        # Convert to lowercase and split
        words = all_titles.lower().split()

        # Stop words to filter out
        stop_words = {
            'and', 'or', 'the', 'a', 'an', 'in', 'of', 'for', 'to', 'with',
            'as', 'at', 'by', 'on', 'is', 'are', 'was', 'were', 'be', 'been'
        }

        # Filter words
        filtered = [
            word.strip(',.!?();:') for word in words
            if word not in stop_words and len(word) > 2
        ]

        # Count frequency
        word_freq = Counter(filtered).most_common(top_n)

        for rank, (word, count) in enumerate(word_freq, 1):
            percentage = (count / len(self.df)) * 100
            bar = "█" * int(percentage)
            print(
                f"{rank:2d}. {word:<20} {count:3d} times ({percentage:5.1f}%) {bar}")

        print()

    def generate_summary_report(self):
        """Generate a comprehensive summary report"""

        print("\n" + "=" * 70)
        print(" COMPREHENSIVE ANALYSIS REPORT")
        print("=" * 70 + "\n")

        self.show_overview()
        self.analyze_top_companies(top_n=10)
        self.analyze_top_locations(top_n=10)
        self.analyze_contract_types()
        self.analyze_job_categories()
        self.analyze_keywords_in_titles(top_n=15)
        self.analyze_salary_insights()

        print("=" * 70)
        print(" ANALYSIS COMPLETE")
        print("=" * 70 + "\n")

    def run(self):
        """Run complete analysis workflow"""

        if self.load_data():
            self.generate_summary_report()
            return True
        return False


# Main execution
if __name__ == "__main__":
    print("\n" + "=" * 70)
    print(" JOB DATA ANALYZER")
    print("=" * 70 + "\n")

    analyzer = JobAnalyzer('jobs_data.csv')
    analyzer.run()
