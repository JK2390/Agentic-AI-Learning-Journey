"""
IMDS Raw Material Cost Tracker - Main CLI Entry Point

Currently supports PDF parsing only. Future versions will include
price fetching and cost calculation.
"""

import argparse
import json
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add current directory to path
sys.path.append(str(Path(__file__).parent))

from agents.parser_agent import PDFParserAgent


def main():
    """Main CLI application."""
    # Load environment variables
    load_dotenv()

    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='IMDS Raw Material Cost Tracker - Extract and analyze material costs from supplier quotes'
    )
    parser.add_argument(
        '--pdf',
        required=True,
        help='Path to the PDF file to process'
    )
    parser.add_argument(
        '--output',
        help='Path to save the output JSON (optional, defaults to stdout)'
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose output'
    )

    args = parser.parse_args()

    # Display banner
    print("="*70)
    print("  IMDS RAW MATERIAL COST TRACKER - PDF Parser v0.1")
    print("="*70)
    print(f"\n[PDF] Processing: {args.pdf}\n")

    # Create parser agent
    try:
        parser_agent = PDFParserAgent()
    except ValueError as e:
        print(f"[ERROR] Configuration Error: {e}")
        print("\nMake sure you have:")
        print("1. Created a .env file (copy from .env.example)")
        print("2. Added your ANTHROPIC_API_KEY to the .env file")
        sys.exit(1)

    # Execute parsing
    result = parser_agent.execute({"pdf_path": args.pdf})

    # Handle result
    if result['success']:
        print("[SUCCESS] PDF PARSING SUCCESSFUL\n")
        print("="*70)
        print("EXTRACTED DATA:")
        print("="*70)

        data = result['data']

        # Display summary
        if data.get('supplier'):
            print(f"\nSupplier: {data['supplier']}")
        if data.get('quote_date'):
            print(f"Quote Date: {data['quote_date']}")

        if data.get('materials'):
            print(f"\nMaterials ({len(data['materials'])} found):")
            print("-"*70)
            for material in data['materials']:
                print(f"  • {material['name']}: {material['percentage']}%")

        if data.get('total_weight_kg'):
            print(f"\nTotal Weight: {data['total_weight_kg']} kg")

        if data.get('warnings'):
            print(f"\n[WARNING] Warnings:")
            for warning in data['warnings']:
                print(f"  • {warning}")

        # Save or display JSON
        json_output = json.dumps(data, indent=2)

        if args.output:
            output_path = Path(args.output)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, 'w') as f:
                f.write(json_output)
            print(f"\n[SAVED] Output saved to: {output_path}")
        else:
            if args.verbose:
                print("\n" + "="*70)
                print("FULL JSON OUTPUT:")
                print("="*70)
                print(json_output)

        print("\n" + "="*70)
        print("[SUCCESS] PROCESSING COMPLETE")
        print("="*70)

    else:
        print("[ERROR] PDF PARSING FAILED\n")
        print("="*70)
        print(f"Error: {result['error']}")
        print("="*70)
        sys.exit(1)


if __name__ == "__main__":
    main()
