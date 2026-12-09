# ResearchMind — Multi-Agent AI Research System

An autonomous, multi-agent AI research assistant powered by **ChatGroq** and **Streamlit**. Given any research topic, the system coordinates specialized agents to search the web, scrape and read sources, draft a structured report, and critique the final output for accuracy and depth.

---

## System Architecture
<img width="3736" height="5837" alt="diagram" src="https://github.com/user-attachments/assets/f7bf33d9-a8ae-4c97-80fa-53c3ab15ef2d" />

### How It Works
1. **User Entrypoints (`app.py` / `pipeline.py`):** Accepts a research topic through an interactive Streamlit web interface or a command-line execution pipeline.
2. **Search Agent (`agents.py`):** Uses a web search tool (`tools.py`) to query the Groq API and discover relevant sources.
3. **Reader Agent (`agents.py`):** Uses a URL scraper tool (`tools.py`) to fetch and extract clean content from web sources.
4. **Writer Chain (`agents.py`):** Synthesizes the extracted information using ChatGroq LLM into a structured research draft.
5. **Critic Chain (`agents.py`):** Reviews and refines the draft using ChatGroq LLM before displaying the final results to the user.

---

## Project Structure

```text
Multi_Agent_AI_Research_System/
├── assets/
│   └── architecture.png   # System workflow & agent architecture diagram
├── app.py                 # Streamlit web application UI
├── pipeline.py            # CLI pipeline entrypoint
├── agents.py              # Search, Reader, Writer, and Critic agents (ChatGroq)
├── tools.py               # Web search and URL scraper utilities
├── requirements.txt       # Python dependencies
└── .gitignore             # Excludes .venv, .env, and Python cache files
