<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Google_Gemini-2.5_Flash-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/CLI-Interactive-blueviolet?style=for-the-badge&logo=windowsterminal&logoColor=white" alt="CLI">
</p>

<h1 align="center">🤖 AI Chat CLI</h1>

<p align="center">
  <strong>An intelligent, context-aware command-line chatbot powered by Google's Gemini 2.5 Flash model with real-time streaming responses and conversation memory.</strong>
</p>

<p align="center">
  <a href="#-features">Features</a> •
  <a href="#-demo">Demo</a> •
  <a href="#%EF%B8%8F-tech-stack">Tech Stack</a> •
  <a href="#-project-structure">Structure</a> •
  <a href="#-getting-started">Getting Started</a> •
  <a href="#-usage">Usage</a> •
  <a href="#-how-it-works">How It Works</a> •
  <a href="#-contributing">Contributing</a> •
  <a href="#-license">License</a>
</p>

---

## 🎯 Overview

**AI Chat CLI** is a lightweight yet powerful terminal-based chatbot that brings the capabilities of Google's latest Gemini 2.5 Flash model directly to your command line. It features real-time streaming output (no waiting for full responses), conversation history tracking for context-aware multi-turn dialogue, and a carefully crafted system prompt that encourages step-by-step explanations with hints — making it an excellent learning companion and productivity tool.

> **Why CLI?** For developers who live in the terminal, context-switching to a browser-based AI chat is a friction point. This tool eliminates that friction entirely.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔄 **Real-time Streaming** | Responses are streamed token-by-token as they're generated — no waiting for the full response |
| 🧠 **Conversation Memory** | Maintains a rolling history of the last 10 exchanges for context-aware follow-up questions |
| 📝 **Step-by-Step Explanations** | System prompt is engineered to provide structured, pedagogical responses with hints before answers |
| ⚡ **Gemini 2.5 Flash** | Powered by Google's fastest and most efficient multimodal model |
| 🔐 **Secure API Key Management** | Uses `.env` file for API key storage — never hardcoded in source |
| 🚪 **Graceful Exit** | Type `exit`, `quit`, or `stop` to cleanly terminate the session |
| 🪶 **Minimal Dependencies** | Only 2 dependencies — keeps the project lean and easy to install |
| 💬 **Natural Greeting Handling** | Distinguishes between casual greetings and substantive questions, adjusting response style accordingly |

---

## 🎬 Demo

<p align="center">
  <img src="assets/demo.png" alt="AI Chat CLI Demo" width="600">
</p>

<details>
<summary>📋 Example Conversation</summary>

```
User: What is recursion in programming?

AI: Great question! Let me break it down step by step.

💡 Hint: Think of it like a mirror reflecting another mirror — it keeps
going until something stops it.

Step 1: Recursion is when a function calls itself to solve a problem.

Step 2: Every recursive function needs a "base case" — a condition that
tells it when to stop. Without this, it would loop forever!

Step 3: Each call works on a smaller piece of the original problem.

Here's a simple example — calculating factorial:

def factorial(n):
    if n == 0:       # Base case: stop here
        return 1
    return n * factorial(n - 1)   # Recursive call

So factorial(4) = 4 × 3 × 2 × 1 = 24 ✅

User: Can you trace through factorial(3)?

AI: Absolutely! Let me walk through it step by step.

💡 Hint: Think of it like stacking boxes — you pile them up, then
unpack them one by one.

Step 1: factorial(3) → returns 3 × factorial(2)
Step 2: factorial(2) → returns 2 × factorial(1)
Step 3: factorial(1) → returns 1 × factorial(0)
Step 4: factorial(0) → returns 1 (base case hit! 🎯)

Now we unwind the stack:
  factorial(0) = 1
  factorial(1) = 1 × 1 = 1
  factorial(2) = 2 × 1 = 2
  factorial(3) = 3 × 2 = 6

Result: factorial(3) = 6 ✅

User: exit
AI Agent Stopped!
```

</details>

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| [**Python 3.10+**](https://www.python.org/) | Core programming language |
| [**Google GenAI SDK**](https://pypi.org/project/google-genai/) | Official Python client for Google's Generative AI models |
| [**Gemini 2.5 Flash**](https://deepmind.google/technologies/gemini/) | Google's fastest multimodal LLM — optimized for speed and efficiency |
| [**python-dotenv**](https://pypi.org/project/python-dotenv/) | Secure environment variable loading from `.env` files |

---

## 📁 Project Structure

```
ai-chat-cli/
├── main.py              # Application entry point — chat loop, streaming, and history
├── requirements.txt     # Python dependencies
├── .env                 # API key configuration (not tracked in git)
├── .gitignore           # Git ignore rules
├── assets/
│   └── demo.png         # Demo screenshot for README
├── README.MD            # This file
└── venv/                # Python virtual environment (not tracked in git)
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10** or higher installed on your system
- A **Google Gemini API key** (free tier available)

### 1. Clone the Repository

```bash
git clone https://github.com/Nithwin/ai-chat-cli.git
cd ai-chat-cli
```

### 2. Create & Activate a Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Linux/macOS:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Get Your Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/apikey)
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Copy the generated key

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```bash
# Create the .env file
echo 'GEMINI_API_KEY="your-api-key-here"' > .env
```

Or manually create `.env` and add:

```env
GEMINI_API_KEY="your-api-key-here"
```

> ⚠️ **Security Note:** Never commit your `.env` file to version control. The included `.gitignore` already excludes it.

### 6. Run the Application

```bash
python main.py
```

---

## 💬 Usage

Once the application starts, you'll see a `User:` prompt. Simply type your message and press Enter.

```
User: Hello!
AI: Hey there! 👋 How can I help you today?

User: Explain how API keys work
AI: Great question! Let me break it down...
```

### Commands

| Command | Action |
|---|---|
| `exit` | Stop the chatbot and exit |
| `quit` | Stop the chatbot and exit |
| `stop` | Stop the chatbot and exit |
| Any other text | Send as a message to Gemini |

### Tips for Best Results

- **Ask follow-up questions** — the chatbot remembers your last 10 exchanges
- **Be specific** — "Explain Python decorators with an example" works better than "decorators"
- **Use it for learning** — the system prompt is designed to give hints before answers, making it great for studying

---

## ⚙️ How It Works

### Architecture Flow

```
┌──────────┐     ┌──────────────┐     ┌───────────────┐     ┌──────────────┐
│          │     │              │     │               │     │              │
│  User    │────▶│  Main Loop   │────▶│  Gemini API   │────▶│  Streaming   │
│  Input   │     │  (main.py)   │     │  (2.5 Flash)  │     │  Response    │
│          │     │              │     │               │     │              │
└──────────┘     └──────┬───────┘     └───────────────┘     └──────────────┘
                        │
                        ▼
                ┌──────────────┐
                │  Conversation │
                │   History    │
                │  (Last 10)   │
                └──────────────┘
```

### Key Implementation Details

#### 1. Streaming Responses
```python
for chunk in client.models.generate_content_stream(
    model="gemini-2.5-flash",
    contents=prompt,
):
    if chunk.text:
        print(chunk.text, end="", flush=True)
```
Instead of waiting for the entire response, the app uses `generate_content_stream()` to print tokens as they arrive, creating a natural "typing" effect.

#### 2. Conversation History (Context Window)
```python
history = []
# ...
current_history = "\n".join(history[-10:])
```
A rolling window of the last **10 messages** (5 user + 5 assistant turns) is maintained and prepended to each new prompt, allowing the model to understand context from previous exchanges.

#### 3. System Prompt Engineering
The developer prompt instructs the model to:
- **Explain step by step** — structured, methodical responses
- **Use simple language** — accessible to beginners
- **Give hints before answers** — encourages critical thinking
- **Handle greetings naturally** — no over-engineering casual conversations

---

## 🗺️ Roadmap

Planned features for future releases:

- [ ] 🎨 **Rich Terminal UI** — Colored output with `rich` library
- [ ] 💾 **Chat Export** — Save conversations to Markdown/JSON files
- [ ] 📎 **File Input** — Attach files for the model to analyze
- [ ] 🔧 **Model Selection** — Switch between Gemini models at runtime
- [ ] 🌐 **Multi-language Support** — System prompts in different languages
- [ ] 📊 **Token Usage Tracking** — Monitor API usage and costs
- [ ] 🔌 **Plugin System** — Extend functionality with custom commands

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'feat: add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Commit Convention

This project follows [Conventional Commits](https://www.conventionalcommits.org/):

| Prefix | Usage |
|---|---|
| `feat:` | New feature |
| `fix:` | Bug fix |
| `docs:` | Documentation |
| `refactor:` | Code refactoring |
| `chore:` | Maintenance tasks |

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Nithwin**

- GitHub: [@Nithwin](https://github.com/Nithwin)

---

<p align="center">
  <strong>⭐ If you found this project helpful, please give it a star!</strong>
</p>

<p align="center">
  Made with ❤️ and Google Gemini
</p>