# AI Research Assistant

A Python-based AI research assistant that uses LangChain agents to conduct research using Wikipedia and web search, with the ability to save results to files.

## Features

- **Multi-source Research**: Combines Wikipedia search and web search capabilities
- **Auto-save Functionality**: Automatically saves research results when requested
- **Structured Output**: Returns research in a structured format with topics, summaries, and sources
- **Flexible LLM Support**: Supports both OpenAI GPT and Anthropic Claude models
- **Error Handling**: Graceful fallback when web search is unavailable

## Setup

1. **Install Dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Keys**:
   Create a `.env` file with your API keys:

   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   ```

3. **Run the Assistant**:
   ```bash
   python main.py
   ```

## Usage

The assistant will prompt you for research topics. You can:

- **Basic Research**: "Tell me about Python programming"
- **Research with Auto-save**: "Research machine learning and save the results"
- **Specific Topics**: "Find information about renewable energy sources"

When you include words like "save", "store", or "keep" in your query, the assistant will automatically save the research results to `research_output.txt`.

## Project Structure

- `main.py`: Main application with LangChain agent setup
- `tools.py`: Custom tools for search, Wikipedia, and file operations
- `requirements.txt`: Python dependencies
- `research_output.txt`: Generated research output file
- `.env`: Environment variables (API keys)

## Tools Available

1. **Wikipedia Search**: Searches Wikipedia for comprehensive information
2. **Web Search**: DuckDuckGo search for current information (with SSL fallback)
3. **File Save**: Saves research results to text files with timestamps

## Models Supported

- OpenAI GPT-4o (default)
- Anthropic Claude-3.5-Sonnet (uncomment in `main.py`)

## Error Handling

The application includes robust error handling for:

- Missing API keys
- SSL/network issues with web search
- File writing permissions
- LLM response parsing errors
