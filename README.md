# 💻 Hardware Q&A Assistant

An AI-powered Linux Hardware Q&A Assistant that collects hardware information from a Linux environment and answers user questions using Google's Gemini API.

## 🚀 Features

- **CPU Information:** Processor model, architecture, physical cores, logical cores and CPU usage.
- **Memory Information:** Total RAM, available RAM and memory usage.
- **Storage Information:** Disk devices, partitions and mount points.
- **GPU Information:** Available graphics and PCI device information.
- **Operating System:** Linux distribution environment and kernel details.
- **AI-Powered Q&A:** Ask questions about your laptop hardware in natural language.
- **Function Calling:** Gemini selects relevant hardware functions to retrieve actual system information.
- **Conversation History:** Supports follow-up questions and conversation reset.
- **Streamlit Interface:** Interactive hardware dashboard and chat interface.
- **Tool Security:** An allowlist restricts execution to approved, read-only hardware functions.

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Streamlit
- psutil
- Linux commands
- pytest
- python-dotenv

## 📁 Project Structure

```text
hardware-assistant/
│
├── app.py
├── ai_assistant.py
├── system_tools.py
├── hardware_parser.py
├── hardware_tools.py
├── test_hardware.py
├── test_gemini.py
├── test_tool_security.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd hardware-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key. Never share or upload your API key.

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## 🧪 Run Tests

Run the security tests:

```bash
python -m pytest -v test_tool_security.py
```

Run all project tests:

```bash
python -m pytest -v
```

## 🔐 Security

The application uses an allowlist of approved hardware functions. Unknown function names are rejected. The approved functions collect hardware information and do not provide arbitrary terminal command execution.

## ⚠️ Environment Note

When running inside WSL2, some hardware information may represent virtualized Linux resources rather than the complete physical laptop hardware.

## 🎯 Project Objective

To build an AI-powered assistant that connects natural-language questions with real-time hardware information using Python, Linux system utilities and Gemini function calling.