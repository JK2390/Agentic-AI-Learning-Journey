# IMDS Raw Material Cost Tracker

A multi-agent system that automates extracting material compositions from IMDS (International Material Data System) PDFs, fetching current market prices, and calculating weighted costs.

## 🎯 Project Status

**Current Phase**: Week 1 - COMPLETED ✅

- [x] Project structure setup
- [x] Dependencies configuration
- [x] PDF Parser Agent - **WORKING!** ✅
- [ ] Price Fetcher Agent (Week 2)
- [ ] Weighted Cost Calculator Agent (Week 3)
- [ ] Full integration (Week 3-4)

**Latest Test Result**: Successfully parsed multi-component IMDS assembly (brake caliper) with intelligent warnings for 200% total (2 components @ 100% each)

## 🏗️ Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────────┐
│  PDF Parser     │ --> │  Price Fetcher  │ --> │ Weighted Cost Calc  │
│     Agent       │     │      Agent      │     │       Agent         │
└─────────────────┘     └─────────────────┘     └─────────────────────┘
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- Claude API key from [Anthropic](https://console.anthropic.com/)

### Installation

1. **Clone or navigate to the project**:
   ```bash
   cd imds-cost-tracker
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env and add your ANTHROPIC_API_KEY
   ```

### Usage

**Parse a PDF** (outputs to console):
```bash
python src/main.py --pdf data/input/sample_imds_quote.pdf
```

**Save output to file**:
```bash
python src/main.py --pdf data/input/sample_imds_quote.pdf --output data/output/result.json
```

**Verbose mode** (shows full JSON):
```bash
python src/main.py --pdf data/input/sample_imds_quote.pdf --verbose
```

**Future (Full Pipeline - Week 3)**:
```bash
python src/main.py --pdf data/input/supplier_quote.pdf --fetch-prices --calculate --output data/output/cost_report.json
```

## 📁 Project Structure

```
imds-cost-tracker/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── .gitignore               # Git ignore rules
├── src/
│   ├── agents/              # Agent implementations
│   │   ├── parser_agent.py  # PDF Parser Agent
│   │   ├── fetcher_agent.py # Price Fetcher Agent (TODO)
│   │   └── calculator_agent.py # Cost Calculator Agent (TODO)
│   ├── tools/               # Reusable utilities
│   │   └── pdf_tools.py     # PDF extraction helpers
│   ├── prompts/             # Agent system prompts
│   │   └── parser_prompt.txt
│   └── main.py              # CLI entry point
├── tests/                   # Unit and integration tests
│   └── test_parser.py
├── data/
│   ├── input/               # Sample PDFs (gitignored)
│   └── output/              # Generated reports (gitignored)
└── docs/                    # Additional documentation
```

## 🧪 Testing

Run tests with pytest:
```bash
pytest tests/
```

## 📚 Learning Journey

This project is part of an 8-12 week learning path to master agentic AI development. See:
- [Learning Path](../docs/learning-path.md) - Week-by-week roadmap
- [Projects Guide](../docs/projects.md) - Detailed feature specifications
- [Learning Notes](../docs/learning-notes.md) - Agentic AI concepts

## 🛠️ Development Roadmap

### Week 1: PDF Parser Agent ✅ COMPLETED
- ✅ Extract material compositions from PDFs
- ✅ Handle various PDF formats (text, tables)
- ✅ Output structured JSON
- ✅ Intelligent multi-component detection
- ✅ Comprehensive warning system

### Week 2: Price Fetcher Agent
- Integrate with commodity pricing APIs
- Implement web scraping fallback
- Add caching for API efficiency

### Week 3: Cost Calculator Agent
- Calculate weighted costs from compositions and prices
- Generate detailed breakdowns
- Export to multiple formats (JSON, CSV)

### Week 4: Integration & Polish
- Orchestrate all three agents
- Error handling and logging
- Simple CLI or web UI

## 💡 Future Enhancements

- [ ] Currency conversion support
- [ ] Historical price tracking
- [ ] Email alerts for price changes
- [ ] Batch processing multiple PDFs
- [ ] Supplier quote comparison
- [ ] Web dashboard

## 📖 References

- [Anthropic Claude API Docs](https://docs.anthropic.com)
- [pdfplumber Documentation](https://github.com/jsvine/pdfplumber)
- [Metals-API](https://metals-api.com/) (for commodity prices)

## 📄 License

This is a learning project. Feel free to use and modify for your own learning!
