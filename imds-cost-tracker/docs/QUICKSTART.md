# Quick Start Guide - PDF Parser Agent

## Setup (5 minutes)

### 1. Install Dependencies

```bash
cd imds-cost-tracker
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure API Key

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your Claude API key
# Get your key from: https://console.anthropic.com/
```

Your `.env` should look like:
```
ANTHROPIC_API_KEY=sk-ant-api03-xxx...
```

### 3. Create a Sample PDF for Testing

Since you probably don't have an IMDS PDF handy, create a simple test PDF:

**Option A: Use a text editor and print to PDF**
1. Create a file `sample_quote.txt` with this content:

```
MATERIAL COMPOSITION QUOTE

Supplier: Acme Automotive Components Inc.
Quote Date: 2026-02-15
Part Number: AC-12345

Material Breakdown:
- Aluminum 6061: 55%
- Steel (Carbon): 30%
- Copper C11000: 10%
- Zinc Alloy: 5%

Total Component Weight: 850 kg
Unit Price: To be calculated based on current market rates
```

2. Open it in a text editor or word processor
3. Print to PDF → Save as `data/input/sample_quote.pdf`

**Option B: Download a sample**
Look for public IMDS documentation PDFs that show example material declarations.

## Running the Parser

### Basic Usage

```bash
python src/main.py --pdf data/input/sample_quote.pdf
```

### Save Output to File

```bash
python src/main.py --pdf data/input/sample_quote.pdf --output data/output/result.json
```

### Verbose Mode

```bash
python src/main.py --pdf data/input/sample_quote.pdf --verbose
```

## Expected Output

You should see something like:

```
======================================================================
  IMDS RAW MATERIAL COST TRACKER - PDF Parser v0.1
======================================================================

📄 Processing: data/input/sample_quote.pdf

✅ PDF PARSING SUCCESSFUL

======================================================================
EXTRACTED DATA:
======================================================================

📦 Supplier: Acme Automotive Components Inc.
📅 Quote Date: 2026-02-15

📊 Materials (4 found):
----------------------------------------------------------------------
  • Aluminum 6061: 55.0%
  • Steel (Carbon): 30.0%
  • Copper C11000: 10.0%
  • Zinc Alloy: 5.0%

⚖️  Total Weight: 850.0 kg

======================================================================
✅ PROCESSING COMPLETE
======================================================================
```

## Testing Directly with the Agent

You can also test the agent directly:

```bash
python src/agents/parser_agent.py data/input/sample_quote.pdf
```

## Running Tests

```bash
pytest tests/ -v
```

## Troubleshooting

### "ANTHROPIC_API_KEY not found"
- Make sure you created `.env` file (copy from `.env.example`)
- Make sure you added your API key to `.env`
- Make sure `.env` is in the `imds-cost-tracker/` directory

### "PDF file not found"
- Check the path to your PDF file
- Make sure you're running from the `imds-cost-tracker/` directory
- Use absolute paths if relative paths don't work

### "Failed to extract PDF content"
- Make sure the file is a valid PDF
- Try opening it in a PDF reader first
- The PDF should contain text (not just images)

## Next Steps

Once the PDF Parser Agent is working:

1. **Week 2**: Implement the Price Fetcher Agent
2. **Week 3**: Implement the Cost Calculator Agent
3. **Week 4**: Integrate all three agents

See [../docs/learning-path.md](../../docs/learning-path.md) for the full roadmap!
