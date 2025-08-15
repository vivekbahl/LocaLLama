"""
Utility functions for the Python Code Generator app
"""
import re
import streamlit as st
from datetime import datetime
from typing import List, Dict, Tuple, Optional

def extract_code_blocks(text: str) -> List[str]:
    """
    Extract Python code blocks from markdown text
    
    Args:
        text (str): Text containing markdown code blocks
        
    Returns:
        List[str]: List of code blocks found in the text
    """
    # Pattern to match code blocks with python, py, or no language specified
    pattern = r'```(?:python|py)?\n(.*?)```'
    matches = re.findall(pattern, text, re.DOTALL)
    return [match.strip() for match in matches]

def format_code_for_display(code: str) -> str:
    """
    Format code for better display in Streamlit
    
    Args:
        code (str): Raw code string
        
    Returns:
        str: Formatted code string
    """
    # Remove extra whitespace and ensure proper indentation
    lines = code.split('\n')
    # Remove empty lines at the beginning and end
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    
    return '\n'.join(lines)

def validate_python_syntax(code: str) -> Tuple[bool, Optional[str]]:
    """
    Validate Python syntax
    
    Args:
        code (str): Python code to validate
        
    Returns:
        Tuple[bool, Optional[str]]: (is_valid, error_message)
    """
    try:
        compile(code, '<string>', 'exec')
        return True, None
    except SyntaxError as e:
        return False, f"Syntax Error: {str(e)}"
    except Exception as e:
        return False, f"Error: {str(e)}"

def truncate_message(message: str, max_length: int = 100) -> str:
    """
    Truncate message for display purposes
    
    Args:
        message (str): Message to truncate
        max_length (int): Maximum length of the message
        
    Returns:
        str: Truncated message
    """
    if len(message) <= max_length:
        return message
    return message[:max_length] + "..."

def get_timestamp() -> str:
    """
    Get current timestamp in a readable format
    
    Returns:
        str: Formatted timestamp
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def save_code_to_session(code: str, description: str) -> None:
    """
    Save generated code to session state for later reference
    
    Args:
        code (str): Generated code
        description (str): Description of the code
    """
    if "saved_codes" not in st.session_state:
        st.session_state.saved_codes = []
    
    st.session_state.saved_codes.append({
        "code": code,
        "description": description,
        "timestamp": get_timestamp()
    })
    
    # Keep only the last 10 saved codes
    if len(st.session_state.saved_codes) > 10:
        st.session_state.saved_codes = st.session_state.saved_codes[-10:]

def get_saved_codes() -> List[Dict]:
    """
    Get saved codes from session state
    
    Returns:
        List[Dict]: List of saved code dictionaries
    """
    return st.session_state.get("saved_codes", [])

def clear_saved_codes() -> None:
    """Clear all saved codes from session state"""
    if "saved_codes" in st.session_state:
        st.session_state.saved_codes = []

def estimate_tokens(text: str) -> int:
    """
    Rough estimation of token count for text
    
    Args:
        text (str): Text to estimate tokens for
        
    Returns:
        int: Estimated token count
    """
    # Rough estimation: 1 token ≈ 4 characters
    return len(text) // 4

def format_model_name(model_name: str) -> str:
    """
    Format model name for display
    
    Args:
        model_name (str): Raw model name
        
    Returns:
        str: Formatted model name
    """
    # Remove common suffixes and format nicely
    formatted = model_name.replace(":latest", "").replace("_", " ").title()
    return formatted

def get_code_complexity_score(code: str) -> str:
    """
    Estimate code complexity based on simple metrics
    
    Args:
        code (str): Python code to analyze
        
    Returns:
        str: Complexity level (Simple, Moderate, Complex)
    """
    lines = len([line for line in code.split('\n') if line.strip()])
    
    # Count various complexity indicators
    complexity_indicators = [
        'class ', 'def ', 'for ', 'while ', 'if ', 'elif ', 'try:', 'except',
        'with ', 'import ', 'from ', 'lambda', '@', 'yield', 'async', 'await'
    ]
    
    indicator_count = sum(code.count(indicator) for indicator in complexity_indicators)
    
    if lines < 10 and indicator_count < 5:
        return "Simple"
    elif lines < 50 and indicator_count < 15:
        return "Moderate"
    else:
        return "Complex" 