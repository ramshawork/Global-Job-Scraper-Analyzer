"""
Configuration Manager
Loads environment variables from .env file
"""

import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

class Config:
    """Configuration class for API credentials and settings"""
    
    # Adzuna API Credentials
    ADZUNA_APP_ID = os.getenv('ADZUNA_APP_ID')
    ADZUNA_APP_KEY = os.getenv('ADZUNA_APP_KEY')
    
    # Search Settings
    DEFAULT_COUNTRY = os.getenv('DEFAULT_COUNTRY', 'pk')
    DEFAULT_QUERY = os.getenv('DEFAULT_QUERY', 'python developer')
    RESULTS_PER_PAGE = int(os.getenv('RESULTS_PER_PAGE', 50))
    
    # API Endpoints
    ADZUNA_BASE_URL = "https://api.adzuna.com/v1/api/jobs"
    
    @classmethod
    def validate(cls):
        """Validate that all required credentials are present"""
        
        if not cls.ADZUNA_APP_ID or not cls.ADZUNA_APP_KEY:
            raise ValueError(
                "❌ API credentials missing!\n"
                "Please set ADZUNA_APP_ID and ADZUNA_APP_KEY in .env file\n"
                "Sign up at: https://developer.adzuna.com/signup"
            )
        
        if cls.ADZUNA_APP_ID == 'your_app_id_here':
            raise ValueError(
                "❌ Please replace 'your_app_id_here' with your actual API credentials in .env file"
            )
        
        print("    Configuration loaded successfully!")
        print(f"   Country: {cls.DEFAULT_COUNTRY}")
        print(f"   Query: {cls.DEFAULT_QUERY}")
        print(f"   Results per page: {cls.RESULTS_PER_PAGE}\n")
        
        return True


# Validate on import
if __name__ != "__main__":
    try:
        Config.validate()
    except ValueError as e:
        print(str(e))