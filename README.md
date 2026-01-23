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

Expected output:
```
User's Query:
What's the weather like in Paris tonight? Will it be suitable for our fireworks display?
🎩 Alfred's Response:
The weather in Paris tonight is windy with a temperature of 68°F. It might not be suitable for a fireworks display due to the windy conditions.

User's Query:
One of our guests is from Qwen. What can you tell me about their most popular model?
🎩 Alfred's Response:
The most popular model from Qwen is Qwen/Qwen2.5-3B-Instruct, with over 15 million downloads.

User's Query:
Tell me about 'Lady Ada Lovelace'. What's her background and how is she related to me?
🎩 Alfred's Response:
Of course. Lady Ada Lovelace is your best friend.

She is a distinguished mathematician and is celebrated for her pioneering work in mathematics and computing. She is often referred to as the first computer programmer for her work on Charles Babbage's Analytical Engine.

Her background is quite fascinating. She was born Augusta Ada Byron, the daughter of the poet Lord Byron. Her mother, Annabella Milbanke, ensured she received a rigorous education in mathematics and science, which was quite unusual for a woman of her time. This upbringing was a deliberate effort to steer her away from her father's more "poetic" and unpredictable nature. Her association with Charles Babbage and her work on his proposed mechanical general-purpose computer, the Analytical Engine, solidified her place in history.

User's Query:
What projects is she currently working on?
🎩 Alfred's Response:
While Lady Ada Lovelace is not working on any projects in the contemporary sense, as she passed away in 1852, her legacy continues to inspire and influence numerous modern initiatives. Her vision for the potential of computers is more relevant today than ever.

For instance, Nvidia recently named their latest graphics processing unit microarchitecture "Ada Lovelace." The Royal Mint has also issued commemorative £2 coins in her honor. There is even a planned AI demonstration for February 2025 that aims to "reanimate" her legacy and her partnership with Charles Babbage through AI-driven storytelling.

So, while you can't ask her about her current work, you can see her influence in many areas of modern technology and science.

User's Query:
I need to speak with 'Dr. Nikola Tesla' about recent advancements in wireless energy. Can you help me prepare for this conversation?
🎩 Alfred's Response:
Of course. It would be a pleasure to help you prepare for your conversation with Dr. Nikola Tesla, your old friend from your university days.

Based on his past work and recent patent, here are a few topics you could discuss to engage him in a meaningful conversation about wireless energy:

*   **His New Patent:** He has recently patented a new wireless energy transmission system. You could start by congratulating him and asking him to elaborate on it. You might ask:
    *   "I heard you've patented a new wireless energy system. How does it improve upon your earlier work?"
    *   "What are the most exciting potential applications of your new system?"

*   **The Wardenclyffe Tower:** You could show your knowledge of his past endeavors by bringing up the Wardenclyffe Tower. This was his ambitious project for a "World Wireless System." You could ask:
    *   "Reflecting on your Wardenclyffe Tower project, what were the biggest lessons you learned, and how have they informed your new patent?"
    *   "Your vision for Wardenclyffe was to provide wireless power to the entire globe. Is that still your ultimate goal?"

*   **The Science Behind It:** His theories were revolutionary for his time, involving the use of the Earth and its atmosphere as electrical conductors. You could delve into the science with questions like:
    *   "I'm fascinated by your theories on using the Earth's resonance. Is that still a key component of your new system?"
    *   "How have modern advancements in materials and technology helped you overcome some of the challenges you faced in the past?"

*   **Personal Touch:** For a bit of small talk to break the ice, you might want to ask him about his passion for pigeons.

He would be delighted to discuss his work with you. I hope this helps you have a fascinating conversation
```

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
