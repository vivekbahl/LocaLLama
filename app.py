import streamlit as st
import ollama
import time
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Python Code Generator with Llama",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .assistant-message {
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
    }
    .code-block {
        background-color: #f5f5f5;
        border: 1px solid #ddd;
        border-radius: 4px;
        padding: 1rem;
        font-family: 'Courier New', monospace;
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "model_name" not in st.session_state:
        st.session_state.model_name = "llama3.2:latest"
    if "temperature" not in st.session_state:
        st.session_state.temperature = 0.7
    if "max_tokens" not in st.session_state:
        st.session_state.max_tokens = 2000

def check_ollama_connection():
    """Check if Ollama is running and accessible"""
    try:
        models = ollama.list()
        return True, models
    except Exception as e:
        return False, str(e)

def get_available_models():
    """Get list of available Ollama models"""
    try:
        models = ollama.list()
        return [model['name'] for model in models['models']]
    except Exception as e:
        st.error(f"Error fetching models: {e}")
        return []

def generate_python_code(prompt, model_name, temperature, max_tokens):
    """Generate Python code using Llama model"""
    system_prompt = """You are an expert Python programmer. Your task is to generate clean, well-documented Python code based on user requirements. 

Guidelines:
1. Always provide complete, runnable Python code
2. Include proper imports and dependencies
3. Add clear comments explaining the logic
4. Follow Python best practices and PEP 8 style guide
5. Include error handling where appropriate
6. Provide example usage if relevant
7. If the request is unclear, make reasonable assumptions and explain them

Format your response with the Python code in a code block, followed by any explanations or usage instructions."""

    try:
        response = ollama.chat(
            model=model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            options={
                "temperature": temperature,
                "num_predict": max_tokens
            }
        )
        return response['message']['content']
    except Exception as e:
        return f"Error generating code: {str(e)}"

def main():
    """Main application function"""
    initialize_session_state()
    
    # Header
    st.markdown('<h1 class="main-header">🐍 Python Code Generator with Llama</h1>', unsafe_allow_html=True)
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Check Ollama connection
        is_connected, connection_info = check_ollama_connection()
        
        if is_connected:
            st.success("✅ Ollama is connected")
            
            # Model selection
            available_models = get_available_models()
            if available_models:
                selected_model = st.selectbox(
                    "Select Model:",
                    available_models,
                    index=0 if st.session_state.model_name not in available_models else available_models.index(st.session_state.model_name)
                )
                st.session_state.model_name = selected_model
            else:
                st.warning("No models found. Please install a Llama model using: `ollama pull llama3.2`")
        else:
            st.error("❌ Ollama is not running")
            st.error(f"Error: {connection_info}")
            st.info("Please start Ollama by running: `ollama serve`")
        
        st.divider()
        
        # Model parameters
        st.subheader("Model Parameters")
        st.session_state.temperature = st.slider(
            "Temperature (Creativity):",
            min_value=0.0,
            max_value=2.0,
            value=st.session_state.temperature,
            step=0.1,
            help="Higher values make output more creative but less focused"
        )
        
        st.session_state.max_tokens = st.slider(
            "Max Tokens:",
            min_value=100,
            max_value=4000,
            value=st.session_state.max_tokens,
            step=100,
            help="Maximum number of tokens in the response"
        )
        
        st.divider()
        
        # Clear chat button
        if st.button("🗑️ Clear Chat History", type="secondary"):
            st.session_state.messages = []
            st.rerun()
        
        # Example prompts
        st.subheader("💡 Example Prompts")
        example_prompts = [
            "Create a function to calculate fibonacci numbers",
            "Write a web scraper for extracting product prices",
            "Build a simple REST API using Flask",
            "Create a data visualization script using matplotlib",
            "Write a file organizer that sorts files by extension"
        ]
        
        for prompt in example_prompts:
            if st.button(f"📝 {prompt}", key=f"example_{prompt[:20]}"):
                st.session_state.messages.append({"role": "user", "content": prompt})
                st.rerun()
    
    # Main chat interface
    st.subheader("💬 Chat Interface")
    
    # Display chat messages
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f'<div class="chat-message user-message"><strong>You:</strong> {message["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-message assistant-message"><strong>Assistant:</strong></div>', unsafe_allow_html=True)
            st.markdown(message["content"])
    
    # Chat input
    user_input = st.chat_input("Describe the Python program you want to create...")
    
    if user_input:
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Check if Ollama is connected before generating
        if not is_connected:
            st.error("Please ensure Ollama is running before generating code.")
            return
        
        # Generate response
        with st.spinner("🤖 Generating Python code..."):
            response = generate_python_code(
                user_input,
                st.session_state.model_name,
                st.session_state.temperature,
                st.session_state.max_tokens
            )
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
        
        # Rerun to display the new messages
        st.rerun()
    
    # Instructions
    if not st.session_state.messages:
        st.info("""
        👋 **Welcome to the Python Code Generator!**
        
        **How to use:**
        1. Make sure Ollama is running locally (`ollama serve`)
        2. Install a Llama model if you haven't already (`ollama pull llama3.2`)
        3. Enter your Python programming request in the chat box below
        4. The AI will generate complete Python code based on your description
        
        **Example requests:**
        - "Create a function to sort a list of dictionaries by a specific key"
        - "Write a script to download images from URLs"
        - "Build a simple calculator with a GUI"
        - "Create a data analysis script for CSV files"
        """)

if __name__ == "__main__":
    main() 