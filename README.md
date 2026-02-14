# 🛍️ Northwind AI Sales Assistant

A conversational analytics assistant that understands natural language and automatically generates SQL queries to analyze sales data from the Northwind database. Built with LangChain, Google Gemini LLM, and Streamlit.

## ✨ Features

- **Natural Language to SQL Translation** - Convert plain English questions into optimized SQL queries
- **Schema-Aware Prompting** - Intelligent context about database structure for accurate query generation
- **List of Values Grounding** - Validates user inputs against actual database values
- **SQL Query Validation** - Ensures generated queries are safe and correct before execution
- **Interactive Chat UI** - User-friendly Streamlit interface for seamless conversation
- **Smart Response Formatting** - Displays query results in clear, interpretable formats

## 🏗️ Architecture

The system consists of several key components:

- **`nl_to_sql_chain.py`** - LangChain chain that converts natural language to SQL using LLM
- **`schema_inspector.py`** - Analyzes database schema and generates context
- **`lov_extractor.py`** - Extracts list of values for validation and grounding
- **`query_executor.py`** - Safely executes SQL queries and formats results
- **`prompt_templates.py`** - Optimized prompts for different query types
- **`app.py`** - Streamlit interface for user interaction

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Database | PostgreSQL |
| LLM Framework | LangChain |
| Language Model | Google Gemini |
| Frontend | Streamlit |
| Sample Data | Northwind Database |

## 📋 Prerequisites

- Python 3.8+
- PostgreSQL 12+
- Google Gemini API key
- pip (Python package manager)

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/sagarM1729/northwind-ai-sales-assistant.git
cd northwind-ai-sales-assistant
```

### 2. Set Up Database

Load the Northwind database:
```bash
psql -U postgres -f db/northwind_ddl.sql
psql -U postgres -f db/northwind_data.sql
```

### 3. Configure Environment

Create a `.env` file in the project root:
```
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=northwind
GOOGLE_API_KEY=your_gemini_api_key
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run Application
```bash
streamlit run src/app.py
```

The application will open in your browser at `http://localhost:8501`

## 📁 Project Structure

```
northwind-ai-sales-assistant/
├── db/
│   ├── northwind_ddl.sql       # Database schema
│   └── northwind_data.sql      # Sample data
├── src/
│   ├── app.py                  # Streamlit application
│   ├── db_connect.py           # Database connection manager
│   ├── schema_inspector.py      # Schema analysis
│   ├── lov_extractor.py        # List of values extraction
│   ├── nl_to_sql_chain.py      # NL-to-SQL chain implementation
│   ├── prompt_templates.py     # LLM prompt templates
│   ├── query_executor.py       # SQL execution & formatting
│   └── test_nl_to_sql.py       # Unit tests
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 💬 Usage Examples

Ask natural language questions about sales data:

- "What are the top 5 products by revenue?"
- "Show me total sales by country for the last quarter"
- "Which customers made the most orders?"
- "What's the average order value?"
- "List all employees and their sales targets"

## 🔒 Security Notes

- Never commit `.env` files with real credentials
- Validate and sanitize all user inputs
- Use parameterized queries to prevent SQL injection
- Store API keys securely in environment variables

## 🧪 Testing

Run unit tests:
```bash
python -m pytest src/test_nl_to_sql.py
```

## 📦 Dependencies

Key packages (see `requirements.txt` for complete list):
- `langchain` - LLM framework
- `google-generativeai` - Google Gemini API
- `psycopg2` - PostgreSQL adapter
- `streamlit` - Web UI framework
- `python-dotenv` - Environment variable management

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a pull request

## 📄 License

This project is open source. See LICENSE file for details.

## 👤 Author

Developed by the NeuLeap team.

## 📞 Support

For issues and questions, please open a GitHub issue or contact the development team.
