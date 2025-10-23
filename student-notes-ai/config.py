import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your_default_secret_key'
    UPLOAD_FOLDER = 'storage/uploads'
    PDF_FOLDER = 'storage/pdfs'
    NOTES_FOLDER = 'storage/notes'
    ALLOWED_EXTENSIONS = {'pdf', 'txt', 'docx', 'pptx'}
    
    # Database configuration
    DATABASE_URI = os.environ.get('DATABASE_URI') or 'sqlite:///site.db'
    
    # AI service configuration
    AI_SERVICE_API_KEY = os.environ.get('AI_SERVICE_API_KEY') or 'your_ai_service_api_key'