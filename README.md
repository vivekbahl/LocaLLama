# 🐍 Python Code Generator with Llama

A modern Streamlit application that leverages locally running Llama models to generate Python code based on natural language descriptions. This app provides an intuitive chat interface where users can describe their programming needs and receive complete, well-documented Python code solutions.

## ✨ Features

- **Interactive Chat Interface**: Natural conversation flow for describing programming requirements
- **Local Llama Integration**: Uses locally running Ollama models for privacy and control
- **Model Selection**: Choose from available Llama models with real-time model switching
- **Configurable Parameters**: Adjust temperature and token limits for customized output
- **Code Validation**: Built-in Python syntax validation for generated code
- **Example Prompts**: Pre-built example requests to get started quickly
- **Modern UI**: Clean, responsive design with custom styling
- **Chat History**: Persistent conversation history during the session
- **Code Export**: Easy copy-paste functionality for generated code

## 🚀 Quick Start

### Prerequisites

1. **Python 3.8+** installed on your system
2. **Ollama** installed and running locally
3. At least one Llama model downloaded

### Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd StreamLitUI
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Ollama** (if not already done)
   ```bash
   # Install Ollama (visit https://ollama.ai for installation instructions)
   
   # Pull a Llama model (recommended)
   ollama pull llama3.2
   
   # Start Ollama server
   ollama serve
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser** and navigate to `http://localhost:8501`

## 🛠️ Configuration

### Environment Variables

Create a `.env` file in the project root to customize settings:

```env
# Ollama Configuration
OLLAMA_HOST=http://localhost:11434
DEFAULT_MODEL=llama3.2:latest

# Streamlit Configuration
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=localhost

# App Configuration
APP_TITLE=Python Code Generator with Llama
MAX_CHAT_HISTORY=50
```

### Model Parameters

- **Temperature**: Controls creativity vs. focus (0.0 - 2.0)
  - Lower values (0.1-0.3): More focused, deterministic output
  - Higher values (0.7-1.0): More creative, varied output

- **Max Tokens**: Maximum length of generated response (100-4000)
  - Adjust based on complexity of expected code

## 📖 Usage Guide

### Basic Usage

1. **Start the application** and ensure Ollama is running
2. **Select your preferred model** from the sidebar
3. **Adjust parameters** if needed (temperature, max tokens)
4. **Enter your request** in the chat input at the bottom
5. **Review the generated code** and copy it to your project

### Example Requests

Try these example prompts to get started:

- "Create a function to calculate fibonacci numbers"
- "Write a web scraper for extracting product prices"
- "Build a simple REST API using Flask"
- "Create a data visualization script using matplotlib"
- "Write a file organizer that sorts files by extension"
- "Build a password generator with customizable options"
- "Create a CSV data analyzer with statistics"

### Best Practices

1. **Be specific** in your requests - include details about:
   - Input/output requirements
   - Libraries you prefer to use
   - Error handling needs
   - Performance considerations

2. **Iterate and refine** - Ask follow-up questions to improve the code:
   - "Add error handling to this function"
   - "Make this code more efficient"
   - "Add documentation and type hints"

3. **Test generated code** - Always review and test the code before using in production

## 🔧 Troubleshooting

### Common Issues

**"Ollama is not running" error**
- Ensure Ollama is installed and running: `ollama serve`
- Check if the service is accessible at `http://localhost:11434`

**"No models found" warning**
- Install a Llama model: `ollama pull llama3.2`
- Verify installation: `ollama list`

**Slow response times**
- Try a smaller model (e.g., `llama3.2:1b` instead of `llama3.2:8b`)
- Reduce max tokens parameter
- Ensure sufficient system resources (RAM, CPU)

**Generated code has syntax errors**
- Try lowering the temperature for more focused output
- Be more specific in your request
- Ask for code review and corrections

### Performance Tips

1. **Model Selection**: Smaller models (1B-3B parameters) are faster but less capable
2. **Token Limits**: Set appropriate max tokens based on expected code length
3. **System Resources**: Ensure adequate RAM (8GB+ recommended for larger models)

## 📁 Project Structure

```
StreamLitUI/
├── app.py              # Main Streamlit application
├── config.py           # Configuration settings
├── utils.py            # Utility functions
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) for the amazing web app framework
- [Ollama](https://ollama.ai/) for local LLM serving
- [Meta](https://ai.meta.com/llama/) for the Llama models

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Review Ollama documentation: https://ollama.ai/docs
3. Check Streamlit documentation: https://docs.streamlit.io

---

**Happy Coding! 🚀** 