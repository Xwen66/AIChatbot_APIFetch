# Python Chatbot - LLM API Fetching Practice

A Python-based chatbot application designed for educational purposes to practice LLM (Large Language Model) API fetching and integration. This project demonstrates how to interact with LLM APIs, build a GUI application, and monitor API processes in real-time.

## 📚 Project Overview

This project is an educational chatbot that helps learners understand:
- How to integrate LLM APIs (specifically DashScope/Qwen API)
- Building GUI applications with Python's tkinter
- Real-time API process monitoring and logging
- Threading for non-blocking API calls
- Conversation history management
- Error handling in API integrations

## ✨ Features

### Chat Interface (Left Panel)
- **Interactive Chat Display**: Real-time conversation with timestamps
- **User Input Area**: Multi-line text input with send button
- **Message Formatting**: Color-coded messages (blue for user, green for assistant)
- **Keyboard Shortcuts**: `Ctrl+Enter` to send messages
- **Conversation History**: Maintains context throughout the conversation

### API Process Monitor (Right Panel)
- **Real-time Logging**: Live updates of API request/response information
- **Request Details**: Shows model, messages, and base URL being used
- **Response Metrics**: Displays token usage, response time, and finish reason
- **Status Updates**: Tracks API call start time, completion time, and duration
- **Error Logging**: Detailed error information with error types
- **Color-coded Categories**: Different colors for REQUEST, RESPONSE, ERROR, INFO, and STATUS logs
- **Clear Log Function**: Button to clear the API process log

### Additional Features
- **Non-blocking API Calls**: Uses threading to prevent UI freezing
- **Status Bar**: Shows current operation status
- **Error Handling**: User-friendly error messages and popups
- **Environment Variable Security**: API key stored securely in environment variables

## 🛠️ Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project
```bash
git clone <repository-url>
cd PyCharmMiscProject
```

### Step 2: Create a Virtual Environment (Recommended)
```bash
# Windows PowerShell
python -m venv .venv

# Activate the virtual environment
.venv\Scripts\Activate.ps1

# Windows CMD
.venv\Scripts\activate.bat

# Linux/Mac
python -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- `openai` (for API client)

Note: `tkinter` comes pre-installed with Python on most systems.

## 🔑 API Setup

This project uses the DashScope API (Alibaba Cloud's Qwen model). To use this chatbot:

1. **Get an API Key**: Sign up at [DashScope](https://dashscope.aliyun.com/) and obtain your API key

2. **Set Environment Variable**:
   
   **Windows PowerShell:**
   ```powershell
   $env:DASHSCOPE_API_KEY="your-api-key-here"
   ```
   
   **Windows CMD:**
   ```cmd
   set DASHSCOPE_API_KEY=your-api-key-here
   ```
   
   **Linux/Mac:**
   ```bash
   export DASHSCOPE_API_KEY="your-api-key-here"
   ```

3. **For Permanent Setup** (Windows):
   - Open System Properties → Environment Variables
   - Add `DASHSCOPE_API_KEY` as a new user variable
   - Restart your terminal/IDE

## 🚀 Usage

### Running the Chatbot Application

```bash
python chatbot.py
```

The application will open a window with:
- **Left side**: Chat interface for conversations
- **Right side**: API process monitor showing real-time API information
- **Bottom**: Status bar showing current operation

### Using the Chatbot

1. **Type your message** in the input area at the bottom left
2. **Click "Send"** or press `Ctrl+Enter` to send
3. **Watch the API monitor** on the right to see:
   - Request being sent
   - Response received
   - Token usage
   - Response time
   - Any errors that occur

### Running the Simple Script

For a basic API test without GUI:

```bash
python script.py
```

This will send a single message and print the response.

## 📁 Project Structure

```
PyCharmMiscProject/
├── chatbot.py          # Main chatbot GUI application
├── script.py           # Simple API test script
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── .venv/             # Virtual environment (created after setup)
```

## 🎓 Educational Value

This project demonstrates:

1. **API Integration**
   - How to use the OpenAI-compatible API client
   - Setting up API keys securely
   - Making API calls and handling responses

2. **GUI Development**
   - Building desktop applications with tkinter
   - Creating split-pane interfaces
   - Managing UI state and updates

3. **Asynchronous Programming**
   - Using threading for non-blocking operations
   - Thread-safe UI updates
   - Background task management

4. **API Monitoring**
   - Logging API requests and responses
   - Tracking performance metrics
   - Error handling and debugging

5. **Best Practices**
   - Environment variables for sensitive data
   - Error handling and user feedback
   - Code organization and structure

## 🔧 Configuration

### Changing the Model

To use a different model, edit `chatbot.py`:

```python
self.model = "qwen-plus-latest"  # Change to your preferred model
```

Available models include:
- `qwen-plus-latest`
- `qwen-turbo-latest`
- `qwen-max-latest`
- And other DashScope models

### Customizing the Interface

You can modify:
- Window size: `self.root.geometry("1200x700")`
- Fonts: `font=("Arial", 10)`
- Colors: `foreground="blue"`
- Panel sizes: `width=50, height=30`

## 🐛 Troubleshooting

### "Please set DASHSCOPE_API_KEY environment variable"
- Make sure you've set the environment variable correctly
- Restart your terminal/IDE after setting the variable
- Verify with: `echo $env:DASHSCOPE_API_KEY` (PowerShell) or `echo $DASHSCOPE_API_KEY` (Linux/Mac)

### Import Errors
- Ensure you've activated your virtual environment
- Run `pip install -r requirements.txt` again
- Check Python version: `python --version` (should be 3.7+)

### API Errors
- Verify your API key is correct
- Check your internet connection
- Ensure you have API credits/quota available
- Review error messages in the API Process Monitor panel

## 📝 Code Examples

### Basic API Call
```python
from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

completion = client.chat.completions.create(
    model="qwen-plus-latest",
    messages=[{"role": "user", "content": "Hello!"}]
)

print(completion.choices[0].message.content)
```

## 🤝 Contributing

This is an educational project. Feel free to:
- Fork the repository
- Add new features
- Improve documentation
- Report issues
- Share your learning experience

## 📄 License

This project is for educational purposes. Please respect the API provider's terms of service.

## 🙏 Acknowledgments

- DashScope/Alibaba Cloud for providing the Qwen API
- OpenAI for the OpenAI-compatible API client library
- Python tkinter for GUI capabilities

## 📚 Learning Resources

- [DashScope Documentation](https://help.aliyun.com/zh/dashscope/)
- [OpenAI Python Library](https://github.com/openai/openai-python)
- [Python tkinter Tutorial](https://docs.python.org/3/library/tkinter.html)
- [Python Threading](https://docs.python.org/3/library/threading.html)

---

**Note**: This project is designed for educational purposes. Always follow best practices for API key security and respect API rate limits and terms of service.
