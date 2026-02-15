# Projects & Implementations

This document tracks your agent projects from concept to completion. Each project builds practical skills while teaching core agentic AI concepts.

---

## Project 1: IMDS Raw Material Cost Tracker

### Overview

**Problem**: Automotive manufacturing companies receive supplier quotes as IMDS (International Material Data System) PDFs containing material compositions. Manually extracting this data, looking up current market prices, and calculating weighted costs is time-consuming and error-prone.

**Solution**: A multi-agent system that automates the entire process from PDF ingestion to cost calculation and reporting.

**Business Value**:
- Saves hours of manual data entry and calculation per quote
- Reduces errors in cost tracking and procurement decisions
- Enables faster quote comparisons across suppliers
- Provides real-time cost visibility based on current market prices

**Skills Learned**:
- PDF parsing and text extraction techniques
- Web scraping and API integration
- Multi-agent orchestration patterns
- Data validation and error handling
- File I/O and data persistence

---

### System Architecture

**Agent Composition**: Three specialized agents working in sequence

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────────┐
│  PDF Parser     │ --> │  Price Fetcher  │ --> │ Weighted Cost Calc  │
│     Agent       │     │      Agent      │     │       Agent         │
└─────────────────┘     └─────────────────┘     └─────────────────────┘
        ↓                       ↓                          ↓
   Extract data          Get current prices      Calculate weighted cost
```

**Data Flow**:
1. User uploads supplier quote (PDF)
2. PDF Parser extracts material list and composition percentages
3. Price Fetcher retrieves current market prices for each material
4. Calculator computes weighted cost based on composition percentages
5. System outputs structured cost report (JSON/CSV/PDF)

---

### Feature 1: PDF Parser Agent

**Complexity**: Beginner | **Estimated Time**: 4-6 hours

#### Capabilities
- Accept PDF file path as input
- Extract text content from PDF documents
- Identify material names and composition percentages
- Parse tables and structured data
- Output structured JSON with material information

#### Implementation Approach
- Use `pdfplumber` or `PyPDF2` for PDF extraction
- Use Claude to interpret and structure extracted text (handles varying formats)
- Handle various PDF layouts and table structures
- Validate extracted data for completeness and accuracy

#### Example Input (PDF content)
```
Raw Material Quote
Supplier: Acme Materials Inc.
Date: 2026-02-15

Material Composition:
Material A: Aluminum 6061 - 60%
Material B: Copper C11000 - 30%
Material C: Zinc Alloy - 10%

Total weight: 1000 kg
Unit price: TBD based on current market rates
```

#### Example Output
```json
{
  "supplier": "Acme Materials Inc.",
  "quote_date": "2026-02-15",
  "materials": [
    {"name": "Aluminum 6061", "percentage": 60},
    {"name": "Copper C11000", "percentage": 30},
    {"name": "Zinc Alloy", "percentage": 10}
  ],
  "total_weight_kg": 1000
}
```

#### Tool Use
- **File reading tool**: Load PDF from disk
- **Text parsing tool**: Extract and structure text (Claude function calling)
- **Data validation tool**: Verify percentages sum to 100%

#### Testing Checklist
- [ ] Handles well-formatted PDFs correctly
- [ ] Extracts all materials and percentages accurately
- [ ] Handles missing or incomplete data gracefully (returns error message)
- [ ] Returns valid JSON output
- [ ] Works with multiple PDF formats (table vs. text-based)

---

### Feature 2: Price Fetcher Agent

**Complexity**: Intermediate | **Estimated Time**: 6-8 hours

#### Capabilities
- Accept material names from Parser Agent
- Query commodity pricing APIs or scrape pricing websites
- Handle API rate limits and network errors
- Cache results to minimize API calls
- Return current market prices with timestamps

#### Implementation Approach
- Research free/paid commodity pricing APIs (e.g., [Metals-API](https://metals-api.com), London Metal Exchange)
- Implement web scraping as fallback using `BeautifulSoup` or `Selenium`
- Use Claude to map material names to API identifiers (e.g., "Aluminum 6061" → "AL")
- Add caching layer (simple file-based JSON cache or Redis for production)
- Handle missing prices with warnings and partial results

#### Example Input
```json
{
  "materials": [
    {"name": "Aluminum 6061", "percentage": 60},
    {"name": "Copper C11000", "percentage": 30},
    {"name": "Zinc Alloy", "percentage": 10}
  ]
}
```

#### Example Output
```json
{
  "prices": [
    {
      "material": "Aluminum 6061",
      "price_per_kg": 2.50,
      "currency": "USD",
      "timestamp": "2026-02-15T10:30:00Z",
      "source": "Metals API"
    },
    {
      "material": "Copper C11000",
      "price_per_kg": 8.75,
      "currency": "USD",
      "timestamp": "2026-02-15T10:30:00Z",
      "source": "Metals API"
    },
    {
      "material": "Zinc Alloy",
      "price_per_kg": 3.20,
      "currency": "USD",
      "timestamp": "2026-02-15T10:30:00Z",
      "source": "Web Scraping - LME"
    }
  ]
}
```

#### Tool Use
- **API calling tool**: HTTP requests to pricing APIs
- **Web scraping tool**: Fallback for materials not in API
- **Caching tool**: Store recent prices to reduce API calls
- **Data transformation tool**: Map material names to API symbols

#### Testing Checklist
- [ ] Successfully fetches prices from API
- [ ] Handles API failures gracefully (retry logic, fallback)
- [ ] Falls back to web scraping when API unavailable
- [ ] Caches results appropriately (respects TTL)
- [ ] Maps material names correctly (fuzzy matching if needed)
- [ ] Returns consistent timestamp format (ISO 8601)

---

### Feature 3: Weighted Cost Calculator Agent

**Complexity**: Beginner-Intermediate | **Estimated Time**: 4-6 hours

#### Capabilities
- Accept material compositions and prices
- Calculate weighted cost: `sum(percentage × price)` for all materials
- Generate detailed cost breakdown report
- Handle missing prices and partial data
- Export results to CSV, JSON, or PDF

#### Implementation Approach
- Use simple Python calculations (no complex math libraries needed)
- Validate input data completeness before calculation
- Use Claude to generate human-readable reports
- Add export functionality (CSV, JSON, optionally PDF via `reportlab`)
- Include visualization options (optional: `matplotlib` charts)

#### Example Input
```json
{
  "materials": [
    {"name": "Aluminum 6061", "percentage": 60, "price_per_kg": 2.50},
    {"name": "Copper C11000", "percentage": 30, "price_per_kg": 8.75},
    {"name": "Zinc Alloy", "percentage": 10, "price_per_kg": 3.20}
  ],
  "total_weight_kg": 1000
}
```

#### Example Output
```json
{
  "weighted_cost_per_kg": 4.445,
  "total_cost": 4445.00,
  "breakdown": [
    {
      "material": "Aluminum 6061",
      "contribution_per_kg": 1.50,
      "total_contribution": 1500.00,
      "percentage_of_total": 33.7
    },
    {
      "material": "Copper C11000",
      "contribution_per_kg": 2.625,
      "total_contribution": 2625.00,
      "percentage_of_total": 59.0
    },
    {
      "material": "Zinc Alloy",
      "contribution_per_kg": 0.32,
      "total_contribution": 320.00,
      "percentage_of_total": 7.2
    }
  ],
  "currency": "USD",
  "calculation_date": "2026-02-15"
}
```

#### Tool Use
- **Calculation tool**: Pure Python (percentage × price calculations)
- **Report generation tool**: Claude for natural language summaries
- **File export tool**: Write to CSV/JSON/PDF formats
- **Validation tool**: Verify percentages sum to 100%, all prices present

#### Testing Checklist
- [ ] Calculates weighted cost correctly (verified with manual calculation)
- [ ] Handles edge cases (0% material, 100% single material)
- [ ] Generates accurate breakdowns (percentages add to 100%)
- [ ] Exports to multiple formats successfully
- [ ] Validates percentages sum to 100% (within tolerance)

---

### Integration: Putting It All Together

#### Orchestration Strategy
- **Pattern**: Simple sequential execution (Pipeline pattern)
- **Data passing**: Each agent passes data to the next via JSON
- **Error handling**: Validate at each stage with rollback capability
- **Logging**: Log all agent interactions for debugging and auditing

#### End-to-End Workflow

```python
# Pseudocode for orchestration
def process_supplier_quote(pdf_path):
    """
    Main orchestrator function that coordinates all three agents.
    """
    # Stage 1: Parse PDF
    print("Stage 1: Parsing PDF...")
    materials = pdf_parser_agent.extract(pdf_path)
    if not materials or not materials.get("materials"):
        return error("Failed to parse PDF - no materials found")

    # Stage 2: Fetch Prices
    print("Stage 2: Fetching current prices...")
    prices = price_fetcher_agent.get_prices(materials["materials"])
    if not prices or not prices.get("prices"):
        return error("Failed to fetch prices for materials")

    # Stage 3: Calculate Weighted Cost
    print("Stage 3: Calculating weighted cost...")
    # Merge materials with prices
    materials_with_prices = merge_data(materials, prices)
    result = calculator_agent.calculate(materials_with_prices)

    # Stage 4: Generate Report
    print("Stage 4: Generating report...")
    report = generate_report(result)

    return {
        "success": True,
        "report": report,
        "raw_data": result
    }
```

#### Error Handling
- **Validate inputs at each stage**: Check data structure and completeness
- **Provide meaningful error messages**: Help user understand what went wrong
- **Allow partial results**: Continue if some prices are missing (with warnings)
- **Log all agent interactions**: Save logs for debugging failed runs

#### User Interface Options

**Phase 1: Command-line interface (CLI)**
```bash
python main.py --pdf supplier_quote.pdf --output report.json
```

**Phase 2: Simple web UI (Flask/FastAPI)**
- Upload PDF via web form
- Display results in browser
- Download report as CSV/PDF

**Phase 3: No-code frontend (n8n form + webhook)**
- n8n form for PDF upload
- Trigger workflow via webhook
- Email report to user

---

### Enhancement Ideas (Future Features)

#### Short-term Enhancements
- [ ] Support multiple currency conversions (EUR, GBP, JPY)
- [ ] Add historical price tracking and trend analysis
- [ ] Email notifications for price changes above threshold
- [ ] Batch processing of multiple PDFs in one run
- [ ] Compare multiple supplier quotes side-by-side

#### Long-term Enhancements
- [ ] Machine learning for price prediction (forecast next week/month)
- [ ] Integration with procurement systems (SAP, Oracle, Coupa)
- [ ] Real-time alerts for price threshold breaches
- [ ] Mobile app interface (iOS/Android)
- [ ] Supplier recommendation engine based on cost history

---

### Project Timeline

- **Week 1**: Project setup, implement PDF Parser Agent
- **Week 2**: Implement Price Fetcher Agent
- **Week 3**: Implement Calculator Agent, integrate all three
- **Week 4**: Testing, error handling, basic UI

---

### Success Criteria

#### Functional Requirements
- [ ] Successfully processes supplier quote PDFs (at least 3 different formats)
- [ ] Fetches accurate current market prices (verified against public sources)
- [ ] Calculates weighted costs correctly (spot-checked manually)
- [ ] Generates readable cost reports (JSON and CSV)
- [ ] Handles errors gracefully (no crashes, clear error messages)

#### Learning Requirements
- [ ] Understand multi-agent orchestration patterns
- [ ] Comfortable with Claude function calling
- [ ] Can debug agent interactions using logs
- [ ] Know when to use code vs. prompts for logic
- [ ] Can extend the system with new features independently

---

### Resources & References

#### APIs & Data Sources
- **Metals-API**: [https://metals-api.com/](https://metals-api.com/) - Free tier available
- **London Metal Exchange**: Public data for commodity prices
- **Alternative**: Web scraping from public commodity tracking sites

#### Libraries
- **PDF**: `pdfplumber`, `PyPDF2`, or `pymupdf` (fitz)
- **Web**: `requests`, `beautifulsoup4`, `selenium` (if dynamic content needed)
- **Claude**: `anthropic` Python SDK
- **Data**: `pandas` (optional, for CSV handling and analysis)

#### Documentation
- [Anthropic Claude function calling guide](https://docs.anthropic.com/claude/docs/tool-use)
- PDF extraction best practices
- Web scraping ethics and legal considerations (robots.txt, rate limiting)

---

## Future Project Ideas

### Project 2: Customer Support Email Classifier
**Concept**: Multi-agent system that reads support emails, classifies by urgency/topic, drafts responses, and routes to appropriate team member.

**Skills Focus**:
- Email integration (IMAP/Gmail API)
- Text classification with Claude
- Response generation and tone matching
- Workflow automation with n8n

**Complexity**: Intermediate | **Estimated Time**: 2-3 weeks

---

### Project 3: Research Assistant Agent
**Concept**: Agent that takes a research question, searches multiple sources (web, papers, documents), synthesizes findings, and generates structured report with citations.

**Skills Focus**:
- Web search integration (Google, Bing APIs)
- Multi-source data aggregation
- Information synthesis with Claude
- Citation management
- RAG (Retrieval-Augmented Generation) patterns

**Complexity**: Advanced | **Estimated Time**: 3-4 weeks

---

### Project 4: Code Review Agent
**Concept**: Agent that reviews pull requests, identifies potential bugs, suggests improvements, and checks style compliance.

**Skills Focus**:
- Git/GitHub API integration
- Code parsing and analysis
- Pattern matching for common issues
- Generating actionable feedback

**Complexity**: Advanced | **Estimated Time**: 3-4 weeks

---

## Project Selection Criteria

When choosing your next project, consider:

### Learning Value
- Does it teach new agent patterns or tools?
- Will it stretch your current skills appropriately?
- Does it fill gaps in your knowledge?

### Practical Value
- Would you or someone else actually use this?
- Does it solve a real problem?
- Could it become a product or portfolio piece?

### Scope Management
- Can you build an MVP in 1-4 weeks?
- Is it well-defined enough to start?
- Can you extend it incrementally?

### Excitement Factor
- Are you personally interested in this domain?
- Will you stay motivated to finish it?
- Does it align with your career goals?

---

## Project Templates

### Basic Project Structure
```
project-name/
├── README.md                 # Project overview and setup instructions
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template (API keys)
├── .gitignore               # Ignore .env, data/, __pycache__
├── src/
│   ├── __init__.py
│   ├── agents/              # Individual agent implementations
│   │   ├── __init__.py
│   │   ├── parser_agent.py
│   │   ├── fetcher_agent.py
│   │   └── orchestrator.py  # Coordinates agents
│   ├── tools/               # Reusable tools and utilities
│   │   ├── __init__.py
│   │   ├── pdf_tools.py
│   │   └── api_client.py
│   ├── prompts/             # Agent system prompts (for easy editing)
│   │   └── parser_prompt.txt
│   └── main.py              # Entry point / CLI
├── tests/                   # Unit and integration tests
│   ├── test_parser.py
│   ├── test_fetcher.py
│   └── test_integration.py
├── data/                    # Input/output data (gitignored)
│   ├── input/
│   └── output/
└── docs/                    # Project-specific documentation
    └── architecture.md
```

### Agent Implementation Template

```python
"""
Template for individual agents.
Each agent should be self-contained with clear input/output contracts.
"""

import anthropic
from typing import Dict, Any, Optional

class AgentName:
    """
    Brief description of what this agent does.
    """

    def __init__(self, claude_client: anthropic.Anthropic, config: Optional[Dict] = None):
        """
        Initialize the agent with Claude client and optional configuration.

        Args:
            claude_client: Anthropic Claude API client
            config: Optional configuration dictionary
        """
        self.client = claude_client
        self.config = config or {}
        self.system_prompt = self._load_system_prompt()

    def _load_system_prompt(self) -> str:
        """Load system prompt from file or define inline."""
        return """
        You are a specialized agent that [describe role and capabilities].

        Your responsibilities:
        - [Responsibility 1]
        - [Responsibility 2]

        Constraints:
        - [Constraint 1]
        - [Constraint 2]
        """

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main execution method that coordinates the agent's workflow.

        Args:
            input_data: Dictionary containing required input fields

        Returns:
            Dictionary containing agent output

        Raises:
            ValueError: If input validation fails
        """
        # 1. Validate input
        self._validate_input(input_data)

        # 2. Call Claude with tools
        try:
            response = self.client.messages.create(
                model="claude-sonnet-4-5-20250929",
                max_tokens=4096,
                system=self.system_prompt,
                messages=[
                    {"role": "user", "content": str(input_data)}
                ],
                tools=self._get_tools()
            )

            # 3. Process response
            result = self._process_response(response)

            # 4. Return structured output
            return {
                "success": True,
                "data": result
            }

        except Exception as e:
            return self._handle_error(e)

    def _validate_input(self, input_data: Dict[str, Any]) -> None:
        """
        Validate input format and completeness.

        Raises:
            ValueError: If validation fails
        """
        required_fields = ["field1", "field2"]  # Define required fields
        for field in required_fields:
            if field not in input_data:
                raise ValueError(f"Missing required field: {field}")

    def _get_tools(self) -> list:
        """Define tools available to this agent."""
        return [
            {
                "name": "tool_name",
                "description": "What this tool does",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "param1": {
                            "type": "string",
                            "description": "Description of param1"
                        }
                    },
                    "required": ["param1"]
                }
            }
        ]

    def _process_response(self, response) -> Any:
        """Process Claude's response and extract relevant data."""
        # Extract and structure the response
        return response.content

    def _handle_error(self, error: Exception) -> Dict[str, Any]:
        """
        Graceful error handling with logging.

        Args:
            error: The exception that occurred

        Returns:
            Error response dictionary
        """
        print(f"Error in {self.__class__.__name__}: {str(error)}")
        return {
            "success": False,
            "error": str(error),
            "agent": self.__class__.__name__
        }
```

---

## Progress Tracking

**Completed Projects**:
- (None yet - you're just getting started!)

**In Progress**:
- IMDS Raw Material Cost Tracker (Status: Planning)

**Planned**:
- (Add future projects as you identify them)

**Ideas Backlog**:
- (Keep a running list of project ideas here as inspiration strikes)

---

**For your learning roadmap**, see [learning-path.md](learning-path.md)
**For theoretical concepts**, see [learning-notes.md](learning-notes.md)
