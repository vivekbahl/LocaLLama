#!/usr/bin/env python3
"""
Runner script for the Python Code Generator with Llama
"""
import subprocess
import sys
import os
from pathlib import Path

def check_requirements():
    """Check if all requirements are installed"""
    try:
        import streamlit
        import ollama
        import dotenv
        print("✅ All required packages are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing required package: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_ollama_service():
    """Check if Ollama service is running"""
    try:
        import ollama
        models = ollama.list()
        print("✅ Ollama service is running")
        
        if models['models']:
            print(f"✅ Found {len(models['models'])} model(s):")
            for model in models['models']:
                print(f"   - {model['name']}")
        else:
            print("⚠️  No models found. Consider running: ollama pull llama3.2")
        
        return True
    except Exception as e:
        print(f"❌ Ollama service not accessible: {e}")
        print("Please ensure Ollama is installed and running: ollama serve")
        return False

def main():
    """Main function to run the application"""
    print("🐍 Python Code Generator with Llama")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not Path("app.py").exists():
        print("❌ app.py not found. Please run this script from the project directory.")
        sys.exit(1)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Check Ollama service
    if not check_ollama_service():
        print("\n⚠️  Ollama service is not running, but you can still start the app.")
        print("The app will show connection errors until Ollama is started.")
        
        response = input("\nDo you want to continue anyway? (y/N): ")
        if response.lower() not in ['y', 'yes']:
            sys.exit(1)
    
    print("\n🚀 Starting Streamlit application...")
    print("The app will open in your default browser at http://localhost:8501")
    print("Press Ctrl+C to stop the application")
    print("-" * 40)
    
    # Run the Streamlit app
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.address", "localhost",
            "--server.port", "8501",
            "--browser.gatherUsageStats", "false"
        ])
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error running application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 