"""
Configuration settings for the Python Code Generator app
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration class"""
    
    # Ollama Configuration
    OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "llama3.2:latest")
    
    # Streamlit Configuration
    STREAMLIT_SERVER_PORT = int(os.getenv("STREAMLIT_SERVER_PORT", 8501))
    STREAMLIT_SERVER_ADDRESS = os.getenv("STREAMLIT_SERVER_ADDRESS", "localhost")
    
    # App Configuration
    APP_TITLE = os.getenv("APP_TITLE", "Python Code Generator with Llama")
    MAX_CHAT_HISTORY = int(os.getenv("MAX_CHAT_HISTORY", 50))
    
    # Model Parameters
    DEFAULT_TEMPERATURE = 0.7
    DEFAULT_MAX_TOKENS = 2000
    MIN_TEMPERATURE = 0.0
    MAX_TEMPERATURE = 2.0
    MIN_TOKENS = 100
    MAX_TOKENS = 4000
    
    # UI Configuration
    SIDEBAR_STATE = "expanded"
    LAYOUT = "wide"
    
    # Example prompts for users
    EXAMPLE_PROMPTS = [
        "Create a function to calculate fibonacci numbers",
        "Write a web scraper for extracting product prices",
        "Build a simple REST API using Flask",
        "Create a data visualization script using matplotlib",
        "Write a file organizer that sorts files by extension",
        "Build a password generator with customizable options",
        "Create a CSV data analyzer with statistics",
        "Write a simple task scheduler using threading"
    ] 