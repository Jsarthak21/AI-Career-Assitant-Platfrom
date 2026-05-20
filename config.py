"""
Configuration Module
Loads environment variables and provides configuration settings
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file if it exists
env_path = Path('.') / '.env'
if env_path.exists():
    load_dotenv(env_path)
    print("✅ Loaded environment variables from .env file")
else:
    print("⚠️  No .env file found, using default/environment variables")

class Config:
    """Application configuration"""
    
    # ============================================
    # Google Gemini AI Configuration
    # ============================================
    @staticmethod
    def get_gemini_api_key():
        """Get Gemini API key from environment variables"""
        # Try multiple environment variable names
        api_key = (
            os.getenv('GEMINI_API_KEY') or 
            os.getenv('GOOGLE_API_KEY') or 
            os.getenv('GOOGLE_GEMINI_API_KEY') or
            'AIzaSyCAjxNnvIyvHwokFB4hDVk93U2lp5C_NIk'  # Default fallback
        )
        
        if api_key and api_key.startswith('AIza'):
            return api_key
        else:
            print("⚠️  Warning: Invalid or missing Gemini API key")
            return None
    
    GEMINI_API_KEY = get_gemini_api_key.__func__()
    GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'models/gemini-2.5-flash')
    AI_TIMEOUT = int(os.getenv('AI_TIMEOUT', '30'))
    AI_MAX_RETRIES = int(os.getenv('AI_MAX_RETRIES', '3'))
    
    # ============================================
    # Flask Application Settings
    # ============================================
    SECRET_KEY = os.getenv('SECRET_KEY', os.urandom(24).hex())
    FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', '5070'))
    
    # ============================================
    # Database Configuration
    # ============================================
    DATABASE_PATH = os.getenv('DATABASE_PATH', 'career_assistant.db')
    
    # ============================================
    # File Upload Settings
    # ============================================
    MAX_UPLOAD_SIZE_MB = int(os.getenv('MAX_UPLOAD_SIZE_MB', '5'))
    MAX_CONTENT_LENGTH = MAX_UPLOAD_SIZE_MB * 1024 * 1024
    ALLOWED_EXTENSIONS = set(os.getenv('ALLOWED_EXTENSIONS', 'pdf,doc,docx,txt').split(','))
    UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', 'uploads')
    
    # ============================================
    # Feature Flags
    # ============================================
    ENABLE_RESUME_ANALYZER = os.getenv('ENABLE_RESUME_ANALYZER', 'True').lower() == 'true'
    ENABLE_INTERVIEW_COACH = os.getenv('ENABLE_INTERVIEW_COACH', 'True').lower() == 'true'
    ENABLE_CAREER_PATH = os.getenv('ENABLE_CAREER_PATH', 'True').lower() == 'true'
    ENABLE_INDUSTRY_TRENDS = os.getenv('ENABLE_INDUSTRY_TRENDS', 'True').lower() == 'true'
    ENABLE_REJECTION_INSIGHTS = os.getenv('ENABLE_REJECTION_INSIGHTS', 'True').lower() == 'true'
    ENABLE_CULTURE_FIT = os.getenv('ENABLE_CULTURE_FIT', 'True').lower() == 'true'
    ENABLE_EMOTION_ANALYSIS = os.getenv('ENABLE_EMOTION_ANALYSIS', 'True').lower() == 'true'
    ENABLE_SALARY_NEGOTIATOR = os.getenv('ENABLE_SALARY_NEGOTIATOR', 'True').lower() == 'true'
    ENABLE_PEER_MATCHING = os.getenv('ENABLE_PEER_MATCHING', 'True').lower() == 'true'
    ENABLE_INTERVIEW_BUDDY = os.getenv('ENABLE_INTERVIEW_BUDDY', 'True').lower() == 'true'
    
    # ============================================
    # Logging Configuration
    # ============================================
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'app.log')
    
    # ============================================
    # Security Settings
    # ============================================
    SESSION_TIMEOUT = int(os.getenv('SESSION_TIMEOUT', '60'))
    PASSWORD_MIN_LENGTH = int(os.getenv('PASSWORD_MIN_LENGTH', '6'))
    
    # ============================================
    # Email Configuration (Optional)
    # ============================================
    SMTP_HOST = os.getenv('SMTP_HOST', 'smtp.gmail.com')
    SMTP_PORT = int(os.getenv('SMTP_PORT', '587'))
    SMTP_USERNAME = os.getenv('SMTP_USERNAME', '')
    SMTP_PASSWORD = os.getenv('SMTP_PASSWORD', '')
    SMTP_USE_TLS = os.getenv('SMTP_USE_TLS', 'True').lower() == 'true'
    
    @classmethod
    def validate_config(cls):
        """Validate critical configuration"""
        issues = []
        
        if not cls.GEMINI_API_KEY:
            issues.append("❌ GEMINI_API_KEY is not set or invalid")
        
        if not cls.SECRET_KEY or cls.SECRET_KEY == 'your_secret_key_here_change_in_production':
            issues.append("⚠️  Using default SECRET_KEY - change this in production!")
        
        if cls.FLASK_DEBUG and cls.FLASK_ENV == 'production':
            issues.append("⚠️  DEBUG mode is enabled in production environment!")
        
        if issues:
            print("\n🔧 Configuration Issues:")
            for issue in issues:
                print(f"  {issue}")
            print()
        else:
            print("✅ Configuration validated successfully")
        
        return len(issues) == 0
    
    @classmethod
    def print_config(cls):
        """Print current configuration (without sensitive data)"""
        print("\n" + "="*50)
        print("📋 Application Configuration")
        print("="*50)
        print(f"Gemini API Key: {'✅ Set' if cls.GEMINI_API_KEY else '❌ Not Set'}")
        print(f"Gemini Model: {cls.GEMINI_MODEL}")
        print(f"Flask Debug: {cls.FLASK_DEBUG}")
        print(f"Flask Environment: {cls.FLASK_ENV}")
        print(f"Host: {cls.HOST}")
        print(f"Port: {cls.PORT}")
        print(f"Database: {cls.DATABASE_PATH}")
        print(f"Upload Folder: {cls.UPLOAD_FOLDER}")
        print(f"Max Upload Size: {cls.MAX_UPLOAD_SIZE_MB}MB")
        print(f"Allowed Extensions: {', '.join(cls.ALLOWED_EXTENSIONS)}")
        print("\n🎯 Feature Flags:")
        print(f"  Resume Analyzer: {'✅' if cls.ENABLE_RESUME_ANALYZER else '❌'}")
        print(f"  Interview Coach: {'✅' if cls.ENABLE_INTERVIEW_COACH else '❌'}")
        print(f"  Career Path: {'✅' if cls.ENABLE_CAREER_PATH else '❌'}")
        print(f"  Industry Trends: {'✅' if cls.ENABLE_INDUSTRY_TRENDS else '❌'}")
        print(f"  Rejection Insights: {'✅' if cls.ENABLE_REJECTION_INSIGHTS else '❌'}")
        print(f"  Culture Fit: {'✅' if cls.ENABLE_CULTURE_FIT else '❌'}")
        print(f"  Emotion Analysis: {'✅' if cls.ENABLE_EMOTION_ANALYSIS else '❌'}")
        print(f"  Salary Negotiator: {'✅' if cls.ENABLE_SALARY_NEGOTIATOR else '❌'}")
        print(f"  Peer Matching: {'✅' if cls.ENABLE_PEER_MATCHING else '❌'}")
        print(f"  Interview Buddy: {'✅' if cls.ENABLE_INTERVIEW_BUDDY else '❌'}")
        print("="*50 + "\n")

# Validate configuration on import
Config.validate_config()

# Print configuration if running directly
if __name__ == "__main__":
    Config.print_config()
