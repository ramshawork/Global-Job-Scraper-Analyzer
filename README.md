# Global Job Scraper & Analyzer

A professional Python-based job data collection and analysis tool that fetches real job listings from multiple countries using the **Adzuna API** and provides comprehensive insights through intelligent data analysis.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![API](https://img.shields.io/badge/API-Adzuna-orange.svg)

---

##  Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Data Schema](#data-schema)
- [Analysis Capabilities](#analysis-capabilities)
- [Sample Output](#sample-output)
- [Technologies](#technologies)
- [API Information](#api-information)
- [Customization](#customization)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

---

##  Overview

This project demonstrates advanced web scraping and data analysis skills by:
- Integrating with the **Adzuna Job Search API** to fetch real-world job data
- Supporting **single-country** and **multi-country** data collection
- Providing **intelligent analysis** that automatically adapts to data type
- Implementing **professional coding practices** (environment variables, error handling, modular design)

Perfect for **portfolio projects**, **job market research**, or **learning API integration and data analysis**.

---

## Features

###  Data Collection
- ✅ **Single Country Scraping** - Target specific job markets (US, UK, Pakistan, India, etc.)
- ✅ **Multi-Country Scraping** - Compare job markets across multiple countries simultaneously
- ✅ **Real Job Data** - Fetches actual job listings with company names, salaries, locations
- ✅ **API-Based** - Legal and ethical data collection using official Adzuna API
- ✅ **Configurable** - Customize search queries, result limits, target countries

###  Data Analysis
- ✅ **Smart Auto-Detection** - Automatically detects single vs multi-country data
- ✅ **Comprehensive Insights** - Top companies, locations, salaries, keywords
- ✅ **Multi-Country Comparison** - Side-by-side stats when analyzing multiple countries
- ✅ **Salary Analysis** - Transparency rates, salary ranges, country comparisons
- ✅ **Keyword Extraction** - Most in-demand skills and job title trends

###  Professional Features
- ✅ **Environment Variables** - Secure API key management with `.env`
- ✅ **Error Handling** - Robust exception handling and rate limiting
- ✅ **Clean Code** - Well-documented, modular, and beginner-friendly
- ✅ **CSV Export** - Data saved for further analysis in Excel/Pandas
- ✅ **Progress Tracking** - Real-time status updates during scraping

---

##  Project Structure
```
Global-Job-Scraper-Analyzer/
│
├── .env                          # API credentials (create this - not in Git)
├── .gitignore                    # Git ignore rules
├── requirements.txt              # Python dependencies
│
├── config.py                     # Configuration loader
├── scraper_adzuna.py            # Single country scraper (e.g., US jobs)
├── scraper_multi_country.py     # Multi-country scraper
├── analyzer.py                   # Smart analyzer (works for both)
│
├── jobs_data.csv                # Output: Single country data
├── multi_country_jobs.csv       # Output: Multi-country data
│
├── README.md                     # This file
└── Understanding.txt             # Learning notes
```

---

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Adzuna API credentials (free signup)

### Step 1: Clone Repository
```bash
git clone https://github.com/ramshawork/Global-Job-Scraper-Analyzer.git
cd Global-Job-Scraper-Analyzer
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

**Dependencies:**
```
requests==2.31.0
pandas==2.1.0
python-dotenv==1.0.0
```

### Step 3: Get API Credentials

1. Sign up at [Adzuna Developer Portal](https://developer.adzuna.com/signup)
2. Create a free account (no credit card required)
3. Get your **Application ID** and **Application Key**
4. Free tier includes: **1000 API calls/month**

### Step 4: Configure Environment

Create a `.env` file in the project root:
```env
# Adzuna API Credentials
ADZUNA_APP_ID=your_application_id_here
ADZUNA_APP_KEY=your_application_key_here

# Search Configuration (optional - has defaults)
DEFAULT_COUNTRY=us
DEFAULT_QUERY=python developer
RESULTS_PER_PAGE=50
```

⚠️ **Important:** Replace `your_application_id_here` with your actual credentials!

---

## 💻 Usage

### Option 1: Single Country Jobs (e.g., United States)

Fetch jobs from a specific country:
```bash
python scraper_adzuna.py
```

**What it does:**
- Fetches 50 developer jobs from the United States
- Saves to `jobs_data.csv`
- Shows real-time progress

**Output:**
```
🇺🇸 ADZUNA USA JOBS SCRAPER
=====================================

Searching for 'developer' in US...
✅ Found 50 jobs!

1. Senior Python Developer @ Google
2. Full Stack Developer @ Meta
3. Data Engineer @ Amazon
...

 50 jobs saved to jobs_data.csv
```

**Customize:**
```python
# Edit scraper_adzuna.py
scrape_adzuna_jobs(
    country='gb',           # Change to 'gb' for UK, 'in' for India, etc.
    query='data scientist',  # Change search term
    max_results=100         # Get more jobs
)
```

---

### Option 2: Multi-Country Comparison

Compare job markets across multiple countries:
```bash
python scraper_multi_country.py
```

**What it does:**
- Fetches jobs from 6 countries (Pakistan, US, UK, India, Australia, Canada)
- 20 jobs per country = 120 total jobs
- Saves to `multi_country_jobs.csv`

**Output:**
```
🌍 MULTI-COUNTRY JOB SCRAPER
=====================================

 Countries to scrape: 6
 Search query: 'python developer'

[1/6] 🔍 Searching Pakistan (PK)...
      ✅ Found 20 jobs in Pakistan

[2/6] 🔍 Searching United States (US)...
      ✅ Found 20 jobs in United States

...

✅ Scraping complete! Total jobs: 120

 Jobs by Country:
   • United States: 20 jobs
   • United Kingdom: 20 jobs
   • Pakistan: 20 jobs
   • India: 20 jobs
   • Australia: 20 jobs
   • Canada: 20 jobs
```

**Customize Countries:**
```python
# Edit scraper_multi_country.py - COUNTRIES list
COUNTRIES = [
    ('us', 'United States'),
    ('gb', 'United Kingdom'),
    ('de', 'Germany'),
    ('fr', 'France'),
    ('au', 'Australia'),
    # Add your countries here
]
```

---

### Option 3: Analyze Data

Run the intelligent analyzer on any dataset:
```bash
# Analyze single country data
python analyzer.py

# Or specify file
python analyzer.py multi_country_jobs.csv
```

**What it does:**
- Automatically detects data type (single/multi-country)
- Generates comprehensive analysis report
- Shows visualizations with ASCII charts

---

## Data Schema

### Single Country Dataset (`jobs_data.csv`)

| Column | Description | Example |
|--------|-------------|---------|
| Job Title | Position name | "Senior Python Developer" |
| Company | Employer name | "Google" |
| Location | City/Region | "San Francisco, California" |
| Description | Job description (truncated) | "We are looking for..." |
| Salary | Salary range | "$120,000 - $180,000" |
| Contract Type | Employment type | "permanent" |
| Category | Job category | "IT Jobs" |
| URL | Application link | "https://..." |
| Created Date | Posting date | "2026-02-08T10:30:00Z" |
| Scraped On | Collection timestamp | "2026-02-08 14:25:33" |

### Multi-Country Dataset (`multi_country_jobs.csv`)

Includes all above columns **plus**:

| Column | Description | Example |
|--------|-------------|---------|
| Country | Country name | "United States" |
| Country Code | ISO code | "US" |

---

## Analysis Capabilities

### Single Country Analysis

When analyzing single country data:
```
📊 DATASET OVERVIEW
Total Jobs: 50
Unique Companies: 45
Unique Locations: 12
Data Source: ADZUNA

 TOP 10 COMPANIES HIRING
1. Google                      5 jobs (10.0%) ██████████
2. Meta                        4 jobs (8.0%)  ████████
3. Amazon                      3 jobs (6.0%)  ██████

📍 TOP 10 LOCATIONS
1. San Francisco, California   8 jobs (16.0%) ████████████████
2. New York, New York          6 jobs (12.0%) ████████████
3. Seattle, Washington         5 jobs (10.0%) ██████████

 TOP 15 KEYWORDS IN JOB TITLES
1. senior                     15 times (30.0%) ██████████████
2. python                     12 times (24.0%) ████████████
3. developer                  10 times (20.0%) ██████████

 SALARY INSIGHTS
Jobs with salary info:    20 (40.0%)
Jobs without salary info: 30 (60.0%)

 Sample Salaries:
  • Senior Python Developer      | Google        | $150,000 - $200,000
  • Data Engineer                | Amazon        | $130,000 - $170,000
```

### Multi-Country Analysis

Additional insights when analyzing multi-country data:
```
Detected: MULTI-COUNTRY data (6 countries)

📊 DATASET OVERVIEW
Total Jobs: 120
Countries Covered: 6
Countries: Pakistan, United States, United Kingdom, India, Australia...

 JOBS BY COUNTRY
1. United States               20 jobs (16.7%) ████████
2. United Kingdom              20 jobs (16.7%) ████████
3. Pakistan                    20 jobs (16.7%) ████████
4. India                       20 jobs (16.7%) ████████
5. Australia                   20 jobs (16.7%) ████████
6. Canada                      20 jobs (16.7%) ████████

 TOP HIRING COMPANY PER COUNTRY
📍 Pakistan           → Systems Limited (5 jobs)
📍 United States      → Google (8 jobs)
📍 United Kingdom     → BBC (6 jobs)
📍 India              → TCS (7 jobs)
📍 Australia          → Atlassian (4 jobs)
📍 Canada             → Shopify (6 jobs)

 TOP 10 COMPANIES HIRING (GLOBAL)
1. Google                      15 jobs (12.5%) ████████████ (US, GB, AU)
2. Systems Limited             10 jobs (8.3%)  ████████ (PK, IN)
3. Amazon                       8 jobs (6.7%)  ██████ (US, CA, GB)

 COUNTRY-BY-COUNTRY COMPARISON
       Country  Total Jobs  Companies  Locations  With Salary
United States          20         18         12           15
United Kingdom         20         19         10           12
    Pakistan           20         15          8            3
       India           20         17          9            5
   Australia           20         18         11           14
      Canada           20         19         10           13

💰 Salary Transparency by Country:
  • United States       15/20 jobs (75.0%)
  • United Kingdom      12/20 jobs (60.0%)
  • Australia           14/20 jobs (70.0%)
  • Canada              13/20 jobs (65.0%)
  • India                5/20 jobs (25.0%)
  • Pakistan             3/20 jobs (15.0%)
```

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3.7+** | Core programming language |
| **Requests** | HTTP library for API calls |
| **Pandas** | Data manipulation and analysis |
| **python-dotenv** | Environment variable management |
| **Collections (Counter)** | Frequency counting and data processing |
| **Adzuna API** | Real-time job data source |

---

##  API Information

### Adzuna Job Search API

- **Documentation:** [https://developer.adzuna.com/docs](https://developer.adzuna.com/docs)
- **Free Tier:** 1000 calls/month
- **Rate Limit:** Handled automatically in code
- **Coverage:** 20+ countries worldwide

### Supported Countries

| Code | Country | Code | Country |
|------|---------|------|---------|
| `us` | United States | `gb` | United Kingdom |
| `pk` | Pakistan | `in` | India |
| `au` | Australia | `ca` | Canada |
| `de` | Germany | `fr` | France |
| `at` | Austria | `br` | Brazil |
| `nl` | Netherlands | `nz` | New Zealand |
| `pl` | Poland | `ru` | Russia |
| `sg` | Singapore | `za` | South Africa |

[Full list](https://developer.adzuna.com/docs/search)

---

##  Customization

### Change Search Query
```python
# In scraper_adzuna.py or scraper_multi_country.py
query='data scientist'      # Search for data science jobs
query='react developer'     # Search for React jobs
query='machine learning'    # Search for ML jobs
```

### Adjust Number of Jobs
```python
# Single country
scrape_adzuna_jobs(max_results=100)  # Get 100 jobs instead of 50

# Multi-country
scraper.scrape_multiple_countries(
    jobs_per_country=50  # 50 jobs per country instead of 20
)
```

### Add/Remove Countries
```python
# In scraper_multi_country.py
COUNTRIES = [
    ('us', 'United States'),
    ('gb', 'United Kingdom'),
    ('de', 'Germany'),        # Add Germany
    ('jp', 'Japan'),          # Add Japan
    # Remove or add countries as needed
]
```

### Filter by Job Type

Edit the API parameters in scrapers:
```python
params = {
    'app_id': APP_ID,
    'app_key': APP_KEY,
    'results_per_page': 50,
    'what': 'python',
    'where': 'remote',           # Add location filter
    'contract_time': 'full_time' # Add contract type filter
}
```

---

##  Sample Output

### Terminal Output During Scraping
```
🇺🇸 ADZUNA USA JOBS SCRAPER
=====================================

🔍 Searching for 'developer' in US...
📡 Sending request to API...
✅ API responded successfully!

📊 Total jobs available: 50

🔄 Processing 50 jobs...
   ✓ Processed 10/50 jobs...
   ✓ Processed 20/50 jobs...
   ✓ Processed 30/50 jobs...
   ✓ Processed 40/50 jobs...
   ✓ Processed 50/50 jobs...

✅ Successfully scraped 50 jobs!

=====================================
💾 DATA SAVED SUCCESSFULLY
=====================================
📁 File: jobs_data.csv
📊 Total Jobs: 50
🏢 Unique Companies: 45
📍 Unique Locations: 28

✅ SUCCESS! Now run analyzer.py
```

---

## 🎓 What I Learned

Through building this project, I gained hands-on experience with:

- **API Integration** - Working with RESTful APIs, handling authentication, rate limiting
- **Data Processing** - Cleaning and structuring real-world messy data
- **Python Best Practices** - Environment variables, modular code, error handling
- **Data Analysis** - Extracting meaningful insights from raw datasets
- **Pandas Proficiency** - DataFrames, groupby, value_counts, data manipulation
- **Version Control** - Git workflow, .gitignore, professional repository structure
- **Documentation** - Writing clear, comprehensive README files

---

##  Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Ideas for Contributions:
- Add more job search APIs (Indeed, LinkedIn, etc.)
- Create data visualizations (matplotlib, seaborn)
- Build a web dashboard (Flask, Streamlit)
- Add email notifications for new jobs
- Implement job alerts based on keywords

---

##  License

This project is licensed under the MIT License - feel free to use it for learning, portfolio, or commercial purposes.
```
MIT License

Copyright (c) 2026 [Ramsha Anwar]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software...
```

---

##  Acknowledgments

- Job data provided by [Adzuna](https://www.adzuna.com/)
- Built as a portfolio project to demonstrate API integration and data analysis skills
- Inspired by the need for transparent job market insights

---

##  Author


-  LinkedIn: [Ramsha Anwar](https://www.linkedin.com/in/ramshaanwar-dev/)
-  GitHub: [@ramshawork](https://github.com/ramshawork)
-  Email: ramshaanwar.work@gmail.com

---

## 📧 Contact & Feedback

Have questions or suggestions? Feel free to:
- Open an issue on GitHub
- Connect with me on LinkedIn
- Send me an email

I'm always happy to discuss job market insights, Python programming, or data analysis!

---

##  Show Your Support

If you found this project useful or learned something from it:

 **Star this repository** to show your appreciation!

It helps others discover the project and motivates me to create more open-source tools.
