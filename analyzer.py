
import pandas as pd
from collections import Counter


class SmartJobAnalyzer:
    """
    Smart analyzer that automatically adapts to:
    - Single country data (Pakistan, US, UK, etc.)
    - Multi-country data (comparison across countries)
    - Remotive data (remote jobs)
    - Adzuna data (location-specific jobs)
    """

    def __init__(self, filename='jobs_data.csv'):
        self.filename = filename
        self.df = None
        self.data_source = None
        self.is_multi_country = False

    def load_data(self):
        """Load and analyze data structure"""
        
        try:
            self.df = pd.read_csv(self.filename)
            print(f" Data loaded: {len(self.df)} jobs\n")
            
            # Auto-detect everything
            self.detect_data_type()
            
            return True

        except FileNotFoundError:
            print(f"❌ File not found: {self.filename}")
            print(" Run scraper first!\n")
            return False

    def detect_data_type(self):
        """Smart detection of data type"""
        
        columns = self.df.columns.tolist()
        
        # Check if multi-country
        if 'Country' in columns or 'Country Code' in columns:
            self.is_multi_country = True
            unique_countries = self.df['Country'].nunique() if 'Country' in columns else 1
            print(f" Detected: MULTI-COUNTRY data ({unique_countries} countries)\n")
        else:
            self.is_multi_country = False
            print("🗺️  Detected: SINGLE COUNTRY/SOURCE data\n")
        
        # Check data source
        if 'Publication Date' in columns or 'Tags' in columns:
            self.data_source = 'remotive'
            print("📡 Source: Remotive API (Remote Jobs)\n")
        elif 'Created' in columns or 'Created Date' in columns:
            self.data_source = 'adzuna'
            print("📡 Source: Adzuna API (Location-based Jobs)\n")
        else:
            self.data_source = 'unknown'
            print("📡 Source: Unknown (Generic analysis)\n")

    def show_overview(self):
        """Dataset overview with country info if available"""
        
        print("=" * 70)
        print(" DATASET OVERVIEW")
        print("=" * 70)
        print(f"Total Jobs: {len(self.df)}")
        print(f"Unique Companies: {self.df['Company'].nunique()}")
        print(f"Unique Locations: {self.df['Location'].nunique()}")
        
        # Multi-country specific info
        if self.is_multi_country:
            print(f"Countries Covered: {self.df['Country'].nunique()}")
            print(f"Countries: {', '.join(self.df['Country'].unique()[:5])}" + 
                  (f"... +{self.df['Country'].nunique()-5} more" if self.df['Country'].nunique() > 5 else ""))
        
        print(f"Data Source: {self.data_source.upper() if self.data_source else 'Unknown'}")
        print()

    def analyze_by_country(self):
        """
        MULTI-COUNTRY SPECIFIC ANALYSIS
        Only runs if Country column exists
        """
        
        if not self.is_multi_country or 'Country' not in self.df.columns:
            return
        
        print("=" * 70)
        print(" JOBS BY COUNTRY")
        print("=" * 70)
        
        country_counts = self.df['Country'].value_counts()
        
        for rank, (country, count) in enumerate(country_counts.items(), 1):
            percentage = (count / len(self.df)) * 100
            bar = "█" * int(percentage / 2)
            print(f"{rank:2d}. {country[:35]:<35} {count:3d} jobs ({percentage:5.1f}%) {bar}")
        
        print()
        
        # Show top company per country
        print("=" * 70)
        print(" TOP HIRING COMPANY PER COUNTRY")
        print("=" * 70)
        
        for country in self.df['Country'].unique()[:10]:  # Top 10 countries
            country_data = self.df[self.df['Country'] == country]
            top_company = country_data['Company'].value_counts().head(1)
            
            if not top_company.empty:
                company_name = top_company.index[0]
                job_count = top_company.values[0]
                print(f"📍 {country:<20} → {company_name[:30]:<30} ({job_count} jobs)")
        
        print()

    def analyze_top_companies(self, top_n=10):
        """Top hiring companies (works for both single & multi)"""
        
        print("=" * 70)
        print(f" TOP {top_n} COMPANIES HIRING")
        print("=" * 70)
        
        company_counts = self.df['Company'].value_counts().head(top_n)
        
        for rank, (company, count) in enumerate(company_counts.items(), 1):
            percentage = (count / len(self.df)) * 100
            bar = "█" * int(percentage)
            
            # If multi-country, show which countries
            if self.is_multi_country:
                countries = self.df[self.df['Company'] == company]['Country'].unique()
                countries_str = f" ({', '.join(countries[:3])}{'...' if len(countries) > 3 else ''})"
            else:
                countries_str = ""
            
            print(f"{rank:2d}. {company[:40]:<40} {count:3d} jobs ({percentage:5.1f}%) {bar}{countries_str}")
        
        print()

    def analyze_top_locations(self, top_n=10):
        """Top locations"""
        
        print("=" * 70)
        print(f"📍 TOP {top_n} LOCATIONS")
        print("=" * 70)
        
        location_counts = self.df['Location'].value_counts().head(top_n)
        
        for rank, (location, count) in enumerate(location_counts.items(), 1):
            percentage = (count / len(self.df)) * 100
            bar = "█" * int(percentage)
            print(f"{rank:2d}. {location[:40]:<40} {count:3d} jobs ({percentage:5.1f}%) {bar}")
        
        print()

    def analyze_job_categories(self):
        """Job categories (if available)"""
        
        if 'Category' not in self.df.columns:
            return
        
        print("=" * 70)
        print("  JOB CATEGORIES")
        print("=" * 70)
        
        category_counts = self.df['Category'].value_counts().head(10)
        
        for category, count in category_counts.items():
            percentage = (count / len(self.df)) * 100
            bar = "█" * int(percentage)
            print(f"{category:<30} {count:3d} jobs ({percentage:5.1f}%) {bar}")
        
        print()

    def analyze_salary_insights(self):
        """Salary analysis with country breakdown if multi-country"""
        
        print("=" * 70)
        print(" SALARY INSIGHTS")
        print("=" * 70)
        
        with_salary = self.df[self.df['Salary'] != 'Not specified']
        without_salary = self.df[self.df['Salary'] == 'Not specified']
        
        total = len(self.df)
        with_pct = (len(with_salary) / total) * 100
        without_pct = (len(without_salary) / total) * 100
        
        print(f"Jobs with salary info:    {len(with_salary):3d} ({with_pct:5.1f}%)")
        print(f"Jobs without salary info: {len(without_salary):3d} ({without_pct:5.1f}%)")
        
        # Multi-country salary breakdown
        if self.is_multi_country and len(with_salary) > 0:
            print(f"\n Salary Transparency by Country:")
            print("-" * 70)
            
            for country in self.df['Country'].unique():
                country_data = self.df[self.df['Country'] == country]
                country_with_salary = country_data[country_data['Salary'] != 'Not specified']
                pct = (len(country_with_salary) / len(country_data)) * 100 if len(country_data) > 0 else 0
                print(f"  • {country:<20} {len(country_with_salary):3d}/{len(country_data):3d} jobs ({pct:5.1f}%)")
        
        # Sample salaries
        if len(with_salary) > 0:
            print(f"\n Sample Salaries:")
            print("-" * 70)
            
            cols = ['Job Title', 'Company', 'Salary']
            if self.is_multi_country:
                cols.insert(0, 'Country')
            
            sample = with_salary[cols].head(10)
            
            for idx, row in sample.iterrows():
                if self.is_multi_country:
                    print(f"  • [{row['Country'][:10]}] {row['Job Title'][:30]:<30} | {row['Salary']}")
                else:
                    print(f"  • {row['Job Title'][:35]:<35} | {row['Company'][:20]:<20} | {row['Salary']}")
        
        print()

    def analyze_keywords(self, top_n=15):
        """Keyword analysis in job titles"""
        
        print("=" * 70)
        print(f" TOP {top_n} KEYWORDS IN JOB TITLES")
        print("=" * 70)
        
        all_titles = ' '.join(self.df['Job Title'].astype(str).values)
        words = all_titles.lower().split()
        
        stop_words = {
            'and', 'or', 'the', 'a', 'an', 'in', 'of', 'for', 'to', 'with',
            'as', 'at', 'by', 'on', 'is', 'are', 'was', 'were', 'be', 'been'
        }
        
        filtered = [
            word.strip(',.!?();:/\\-') for word in words
            if word not in stop_words and len(word) > 2
        ]
        
        word_freq = Counter(filtered).most_common(top_n)
        
        for rank, (word, count) in enumerate(word_freq, 1):
            percentage = (count / len(self.df)) * 100
            bar = "█" * int(percentage)
            print(f"{rank:2d}. {word:<20} {count:3d} times ({percentage:5.1f}%) {bar}")
        
        print()

    def compare_countries_side_by_side(self):
        """
        ADVANCED MULTI-COUNTRY COMPARISON
        Shows side-by-side stats for each country
        """
        
        if not self.is_multi_country:
            return
        
        print("=" * 70)
        print("COUNTRY-BY-COUNTRY COMPARISON")
        print("=" * 70)
        
        countries = self.df['Country'].unique()
        
        # Create comparison table
        comparison = []
        
        for country in countries:
            country_data = self.df[self.df['Country'] == country]
            
            comparison.append({
                'Country': country,
                'Total Jobs': len(country_data),
                'Companies': country_data['Company'].nunique(),
                'Locations': country_data['Location'].nunique(),
                'With Salary': len(country_data[country_data['Salary'] != 'Not specified'])
            })
        
        comp_df = pd.DataFrame(comparison).sort_values('Total Jobs', ascending=False)
        
        print(comp_df.to_string(index=False))
        print()

    def generate_report(self):
        """Generate complete analysis report"""
        
        print("\n" + "=" * 70)
        print("COMPREHENSIVE ANALYSIS REPORT")
        print("=" * 70 + "\n")
        
        # Overview
        self.show_overview()
        
        # Multi-country specific analyses
        if self.is_multi_country:
            self.analyze_by_country()
            self.compare_countries_side_by_side()
        
        # Common analyses
        self.analyze_top_companies(top_n=10)
        self.analyze_top_locations(top_n=10)
        self.analyze_job_categories()
        self.analyze_keywords(top_n=15)
        self.analyze_salary_insights()
        
        print("=" * 70)
        print(" ANALYSIS COMPLETE")
        print("=" * 70 + "\n")

    def run(self):
        """Main execution"""
        
        if self.load_data():
            self.generate_report()
            return True
        return False


# Main execution
if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("SMART JOB DATA ANALYZER")
    print("   (Auto-detects Single/Multi Country)")
    print("=" * 70 + "\n")
    
    # You can specify different CSV files
    import sys
    
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        filename = 'jobs_data.csv'
    
    analyzer = SmartJobAnalyzer(filename)
    analyzer.run()