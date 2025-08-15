#!/usr/bin/env pwsh
<#
.SYNOPSIS
    Setup script to create a .env file for the Python Code Generator with Llama application

.DESCRIPTION
    This script creates a comprehensive .env file with all necessary configuration settings
    for the Streamlit application. It includes interactive prompts for customization and
    automatic detection of system settings.

.EXAMPLE
    .\setup-env.ps1
    Creates a .env file with default settings

.EXAMPLE
    .\setup-env.ps1 -Interactive
    Creates a .env file with interactive prompts for customization
#>

param(
    [switch]$Interactive = $false,
    [switch]$Force = $false
)

# Color functions for better output
function Write-ColorOutput {
    param(
        [string]$Message,
        [string]$Color = "White"
    )
    
    $colorMap = @{
        "Red" = [ConsoleColor]::Red
        "Green" = [ConsoleColor]::Green
        "Yellow" = [ConsoleColor]::Yellow
        "Blue" = [ConsoleColor]::Blue
        "Cyan" = [ConsoleColor]::Cyan
        "Magenta" = [ConsoleColor]::Magenta
        "White" = [ConsoleColor]::White
    }
    
    Write-Host $Message -ForegroundColor $colorMap[$Color]
}

function Write-Header {
    param([string]$Title)
    Write-Host ""
    Write-ColorOutput "=" * 60 "Cyan"
    Write-ColorOutput "  $Title" "Cyan"
    Write-ColorOutput "=" * 60 "Cyan"
    Write-Host ""
}

function Test-OllamaInstallation {
    try {
        $ollamaVersion = ollama --version 2>$null
        if ($ollamaVersion) {
            Write-ColorOutput "✅ Ollama is installed: $ollamaVersion" "Green"
            return $true
        }
    }
    catch {
        Write-ColorOutput "❌ Ollama is not installed or not in PATH" "Red"
        return $false
    }
    return $false
}

function Test-OllamaService {
    try {
        $response = Invoke-RestMethod -Uri "http://localhost:11434/api/tags" -Method GET -TimeoutSec 5 -ErrorAction SilentlyContinue
        if ($response) {
            Write-ColorOutput "✅ Ollama service is running" "Green"
            if ($response.models -and $response.models.Count -gt 0) {
                Write-ColorOutput "✅ Found $($response.models.Count) model(s):" "Green"
                foreach ($model in $response.models) {
                    Write-ColorOutput "   - $($model.name)" "White"
                }
                return $response.models[0].name
            } else {
                Write-ColorOutput "⚠️  No models found" "Yellow"
                return $null
            }
        }
    }
    catch {
        Write-ColorOutput "❌ Ollama service is not running" "Red"
        return $null
    }
}

function Get-UserInput {
    param(
        [string]$Prompt,
        [string]$Default,
        [string]$Description = ""
    )
    
    if ($Description) {
        Write-ColorOutput "  $Description" "Yellow"
    }
    
    $input = Read-Host "$Prompt [$Default]"
    if ([string]::IsNullOrWhiteSpace($input)) {
        return $Default
    }
    return $input
}

function Main {
    Write-Header "Python Code Generator with Llama - Environment Setup"
    
    # Check if .env file already exists
    $envPath = Join-Path $PWD ".env"
    if (Test-Path $envPath -and -not $Force) {
        Write-ColorOutput "⚠️  .env file already exists at: $envPath" "Yellow"
        $overwrite = Read-Host "Do you want to overwrite it? (y/N)"
        if ($overwrite -notmatch "^[Yy]") {
            Write-ColorOutput "❌ Setup cancelled by user" "Red"
            exit 1
        }
    }
    
    # Initialize configuration with defaults
    $config = @{
        # Ollama Configuration
        OLLAMA_HOST = "http://localhost:11434"
        DEFAULT_MODEL = "llama3.2:latest"
        
        # Streamlit Configuration
        STREAMLIT_SERVER_PORT = "8501"
        STREAMLIT_SERVER_ADDRESS = "localhost"
        STREAMLIT_SERVER_HEADLESS = "true"
        STREAMLIT_BROWSER_GATHER_USAGE_STATS = "false"
        
        # App Configuration
        APP_TITLE = "Python Code Generator with Llama"
        MAX_CHAT_HISTORY = "50"
        
        # Model Parameters
        DEFAULT_TEMPERATURE = "0.7"
        DEFAULT_MAX_TOKENS = "2000"
        MIN_TEMPERATURE = "0.0"
        MAX_TEMPERATURE = "2.0"
        MIN_TOKENS = "100"
        MAX_TOKENS = "4000"
        
        # Security Settings
        ENABLE_CORS = "false"
        ALLOWED_ORIGINS = "localhost,127.0.0.1"
        
        # Logging Configuration
        LOG_LEVEL = "INFO"
        ENABLE_DEBUG = "false"
        
        # Performance Settings
        CACHE_TTL = "3600"
        MAX_CONCURRENT_REQUESTS = "5"
        REQUEST_TIMEOUT = "300"
        
        # UI Configuration
        THEME_PRIMARY_COLOR = "#1f77b4"
        THEME_BACKGROUND_COLOR = "#ffffff"
        THEME_SECONDARY_BACKGROUND_COLOR = "#f0f2f6"
        THEME_TEXT_COLOR = "#262730"
        SIDEBAR_STATE = "expanded"
        LAYOUT = "wide"
    }
    
    # Check Ollama installation and service
    Write-Header "Checking Ollama Installation"
    $ollamaInstalled = Test-OllamaInstallation
    $defaultModel = Test-OllamaService
    
    if ($defaultModel) {
        $config.DEFAULT_MODEL = $defaultModel
    }
    
    if (-not $ollamaInstalled) {
        Write-ColorOutput "⚠️  Ollama is not installed. Please install it from https://ollama.ai" "Yellow"
        Write-ColorOutput "   You can still create the .env file and install Ollama later." "Yellow"
    }
    
    # Interactive configuration
    if ($Interactive) {
        Write-Header "Interactive Configuration"
        
        Write-ColorOutput "🔧 Ollama Settings" "Cyan"
        $config.OLLAMA_HOST = Get-UserInput -Prompt "Ollama Host" -Default $config.OLLAMA_HOST -Description "URL where Ollama service is running"
        $config.DEFAULT_MODEL = Get-UserInput -Prompt "Default Model" -Default $config.DEFAULT_MODEL -Description "Default Llama model to use"
        
        Write-ColorOutput "`n🌐 Streamlit Settings" "Cyan"
        $config.STREAMLIT_SERVER_PORT = Get-UserInput -Prompt "Server Port" -Default $config.STREAMLIT_SERVER_PORT -Description "Port for the Streamlit server"
        $config.STREAMLIT_SERVER_ADDRESS = Get-UserInput -Prompt "Server Address" -Default $config.STREAMLIT_SERVER_ADDRESS -Description "Address to bind the server"
        
        Write-ColorOutput "`n📱 App Settings" "Cyan"
        $config.APP_TITLE = Get-UserInput -Prompt "App Title" -Default $config.APP_TITLE -Description "Title displayed in the browser tab"
        $config.MAX_CHAT_HISTORY = Get-UserInput -Prompt "Max Chat History" -Default $config.MAX_CHAT_HISTORY -Description "Maximum number of chat messages to keep"
        
        Write-ColorOutput "`n🎛️ Model Parameters" "Cyan"
        $config.DEFAULT_TEMPERATURE = Get-UserInput -Prompt "Default Temperature" -Default $config.DEFAULT_TEMPERATURE -Description "Default creativity level (0.0-2.0)"
        $config.DEFAULT_MAX_TOKENS = Get-UserInput -Prompt "Default Max Tokens" -Default $config.DEFAULT_MAX_TOKENS -Description "Default maximum response length"
        
        Write-ColorOutput "`n🎨 Theme Settings" "Cyan"
        $config.THEME_PRIMARY_COLOR = Get-UserInput -Prompt "Primary Color" -Default $config.THEME_PRIMARY_COLOR -Description "Primary theme color (hex code)"
        $config.LAYOUT = Get-UserInput -Prompt "Layout" -Default $config.LAYOUT -Description "App layout (wide/centered)"
    }
    
    # Generate .env file content
    Write-Header "Generating .env File"
    
    $envContent = @"
# =============================================================================
# Python Code Generator with Llama - Environment Configuration
# Generated on: $(Get-Date -Format "yyyy-MM-dd HH:mm:ss")
# =============================================================================

# -----------------------------------------------------------------------------
# Ollama Configuration
# -----------------------------------------------------------------------------
# URL where Ollama service is running
OLLAMA_HOST=$($config.OLLAMA_HOST)

# Default Llama model to use (must be installed via 'ollama pull <model>')
DEFAULT_MODEL=$($config.DEFAULT_MODEL)

# -----------------------------------------------------------------------------
# Streamlit Server Configuration
# -----------------------------------------------------------------------------
# Port for the Streamlit server
STREAMLIT_SERVER_PORT=$($config.STREAMLIT_SERVER_PORT)

# Address to bind the server (localhost for local access only)
STREAMLIT_SERVER_ADDRESS=$($config.STREAMLIT_SERVER_ADDRESS)

# Run in headless mode (no browser auto-open)
STREAMLIT_SERVER_HEADLESS=$($config.STREAMLIT_SERVER_HEADLESS)

# Disable usage statistics collection
STREAMLIT_BROWSER_GATHER_USAGE_STATS=$($config.STREAMLIT_BROWSER_GATHER_USAGE_STATS)

# -----------------------------------------------------------------------------
# Application Configuration
# -----------------------------------------------------------------------------
# Title displayed in the browser tab and header
APP_TITLE=$($config.APP_TITLE)

# Maximum number of chat messages to keep in session
MAX_CHAT_HISTORY=$($config.MAX_CHAT_HISTORY)

# -----------------------------------------------------------------------------
# Model Parameters
# -----------------------------------------------------------------------------
# Default temperature for model responses (0.0 = focused, 2.0 = creative)
DEFAULT_TEMPERATURE=$($config.DEFAULT_TEMPERATURE)

# Default maximum tokens in model responses
DEFAULT_MAX_TOKENS=$($config.DEFAULT_MAX_TOKENS)

# Minimum and maximum allowed temperature values
MIN_TEMPERATURE=$($config.MIN_TEMPERATURE)
MAX_TEMPERATURE=$($config.MAX_TEMPERATURE)

# Minimum and maximum allowed token values
MIN_TOKENS=$($config.MIN_TOKENS)
MAX_TOKENS=$($config.MAX_TOKENS)

# -----------------------------------------------------------------------------
# Security Settings
# -----------------------------------------------------------------------------
# Enable CORS for cross-origin requests
ENABLE_CORS=$($config.ENABLE_CORS)

# Allowed origins for CORS (comma-separated)
ALLOWED_ORIGINS=$($config.ALLOWED_ORIGINS)

# -----------------------------------------------------------------------------
# Logging Configuration
# -----------------------------------------------------------------------------
# Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
LOG_LEVEL=$($config.LOG_LEVEL)

# Enable debug mode for development
ENABLE_DEBUG=$($config.ENABLE_DEBUG)

# -----------------------------------------------------------------------------
# Performance Settings
# -----------------------------------------------------------------------------
# Cache time-to-live in seconds
CACHE_TTL=$($config.CACHE_TTL)

# Maximum concurrent requests to handle
MAX_CONCURRENT_REQUESTS=$($config.MAX_CONCURRENT_REQUESTS)

# Request timeout in seconds
REQUEST_TIMEOUT=$($config.REQUEST_TIMEOUT)

# -----------------------------------------------------------------------------
# UI Theme Configuration
# -----------------------------------------------------------------------------
# Primary color for the theme (hex code)
THEME_PRIMARY_COLOR=$($config.THEME_PRIMARY_COLOR)

# Background color (hex code)
THEME_BACKGROUND_COLOR=$($config.THEME_BACKGROUND_COLOR)

# Secondary background color (hex code)
THEME_SECONDARY_BACKGROUND_COLOR=$($config.THEME_SECONDARY_BACKGROUND_COLOR)

# Text color (hex code)
THEME_TEXT_COLOR=$($config.THEME_TEXT_COLOR)

# Default sidebar state (expanded/collapsed)
SIDEBAR_STATE=$($config.SIDEBAR_STATE)

# App layout (wide/centered)
LAYOUT=$($config.LAYOUT)

# -----------------------------------------------------------------------------
# Development Settings (uncomment for development)
# -----------------------------------------------------------------------------
# STREAMLIT_SERVER_RUN_ON_SAVE=true
# STREAMLIT_SERVER_FILE_WATCHER_TYPE=auto
# STREAMLIT_LOGGER_LEVEL=debug

# -----------------------------------------------------------------------------
# Production Settings (uncomment for production deployment)
# -----------------------------------------------------------------------------
# STREAMLIT_SERVER_ENABLE_CORS=false
# STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION=true
# STREAMLIT_SERVER_MAX_UPLOAD_SIZE=200
# STREAMLIT_SERVER_MAX_MESSAGE_SIZE=200

# =============================================================================
# End of Configuration
# =============================================================================
"@

    # Write .env file
    try {
        $envContent | Out-File -FilePath $envPath -Encoding UTF8 -Force
        Write-ColorOutput "✅ Successfully created .env file at: $envPath" "Green"
    }
    catch {
        Write-ColorOutput "❌ Failed to create .env file: $($_.Exception.Message)" "Red"
        exit 1
    }
    
    # Display next steps
    Write-Header "Next Steps"
    Write-ColorOutput "1. Review the generated .env file and adjust settings as needed" "Yellow"
    Write-ColorOutput "2. Ensure Ollama is installed and running:" "Yellow"
    Write-ColorOutput "   - Install: https://ollama.ai" "White"
    Write-ColorOutput "   - Pull a model: ollama pull llama3.2" "White"
    Write-ColorOutput "   - Start service: ollama serve" "White"
    Write-ColorOutput "3. Install Python dependencies: pip install -r requirements.txt" "Yellow"
    Write-ColorOutput "4. Run the application: python run.py" "Yellow"
    Write-Host ""
    Write-ColorOutput "🎉 Environment setup complete!" "Green"
}

# Run the main function
Main 