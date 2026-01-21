# Agentic RAG with Google ADK

> An intelligent agent system demonstrating Retrieval-Augmented Generation (RAG) using Google's Agent Development Kit (ADK), adapted from the [HuggingFace Agentic AI Course Unit 3](https://huggingface.co/spaces/agents-course/Unit_3_Agentic_RAG/tree/main).

## 🎩 Overview

This project showcases an agentic RAG system themed around "Alfred the Butler" - a helpful AI assistant managing party guest inquiries. The agent can retrieve guest information from a knowledge base, check weather conditions, lookup HuggingFace model statistics, and search the web for additional context.

Originally built for the HuggingFace course using their Transformers Agents framework, this implementation has been adapted to use **Google's Agent Development Kit (ADK)** with the **Gemini 2.5 Flash** model.

## ✨ Features

- **🔍 RAG-based Guest Information Retrieval**: Uses BM25 ranking algorithm to search through party guest profiles
- **🌤️ Weather Information**: Provides weather updates for any location
- **🤗 HuggingFace Hub Integration**: Fetches model statistics and download counts
- **🌐 Web Search Capability**: Multi-agent architecture with a dedicated search sub-agent
- **⚡ Async Operation**: Built with Python's asyncio for efficient concurrent processing
- **🧠 Powered by Gemini**: Utilizes Google's Gemini 2.5 Flash model via ADK

## 🏗️ Architecture

The system comprises a **Root Agent** (`alfred_agent`), the main orchestrator that handles user queries and delegates to appropriate tools.

### Tools Available

1. **guest_info_tool**: Retrieves guest information using BM25 search over a guest dataset
2. **weather_info_tool**: Provides weather information (demo implementation)
3. **hub_stats_tool**: Fetches most downloaded model for a given HuggingFace author
4. **search_tool**: Web search via delegated sub-agent

## 📦 Installation

### Prerequisites

- Python 3.8+
- Google Cloud account with ADK access
- HuggingFace account (for dataset access)

### Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd hf_unit3_agentic_rag_adk
   ```

2. **Create a virtual environment**:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   uv pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   
   Create a `.env` file in the project root:
   ```env
   # Add your Google ADK credentials here
   GOOGLE_API_KEY=your_api_key_here
   # Or configure Google Cloud authentication
   ```

## 🚀 Usage

### Running the Demo

The `app.py` file includes several example queries:

```bash
python app.py
```

This will execute a series of predefined queries:
- Weather information for fireworks display
- Information about Qwen's most popular model
- Guest background information (Lady Ada Lovelace)
- Follow-up questions using conversation context
- Preparation for conversations with specific guests

### Custom Queries

You can modify `app.py` or create your own script:

```python
import asyncio
from app import call_agent_async

query = "What's the weather like in London?"
response = asyncio.run(call_agent_async(query))
print(response)
```

## 📁 Project Structure

```
hf_unit3_agentic_rag_adk/
├── app.py              # Main application entry point
├── agent.py            # Root agent definition and configuration
├── retriever.py        # BM25-based RAG retrieval implementation
├── tools.py            # Tool definitions (weather, hub stats, search)
├── requirements.txt    # Python dependencies
├── .env                # Environment variables (create this)
└── README.md           # This file
```

## 🔧 How It Works

### RAG Pipeline

1. **Document Loading**: Guest profiles are loaded from a HuggingFace dataset in Parquet format
2. **Indexing**: Documents are tokenized and indexed using BM25Okapi
3. **Retrieval**: User queries are tokenized and matched against the corpus using BM25 scoring
4. **Generation**: Retrieved context is passed to the Gemini model for natural language response generation

### Agent Flow

```
User Query → Root Agent → Tool Selection → Tool Execution → Response Generation
                ↓
        (Optional: Search Sub-Agent for web queries)
```

## 🎓 Learning Objectives

This project demonstrates:

- ✅ Building agentic systems with Google ADK
- ✅ Implementing RAG with traditional IR methods (BM25)
- ✅ Multi-agent architectures and tool delegation
- ✅ Integrating external APIs (HuggingFace Hub, Google Search)
- ✅ Async programming patterns in Python
- ✅ Session management and conversation state

## 🙏 Credits

- **Original Course**: [HuggingFace Agentic AI Course - Unit 3: Agentic RAG](https://huggingface.co/learn/agents-course/unit3)
- **Original Implementation**: [HuggingFace Spaces - Unit_3_Agentic_RAG](https://huggingface.co/spaces/agents-course/Unit_3_Agentic_RAG/tree/main)
- **Adapted to use**: [Google Agent Development Kit (ADK)](https://github.com/google/genai-adk)

## 📝 License

This project is provided as-is for educational purposes. Please refer to the original HuggingFace course materials for their licensing terms.

## 🤝 Contributing

Feel free to open issues or submit pull requests if you find bugs or have suggestions for improvements!

---

**Note**: This is an educational project adapted from HuggingFace's course material to demonstrate Google ADK capabilities. The weather tool uses mock data, and the guest dataset is for demonstration purposes only.
