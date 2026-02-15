"""
PDF Parser Agent for extracting material composition data from IMDS quotes.

This agent uses Claude to interpret PDF content and extract structured data
about material compositions, suppliers, and quantities.
"""

import anthropic
import json
import os
from typing import Dict, Any, Optional
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

from tools.pdf_tools import format_pdf_content, validate_pdf_exists


class PDFParserAgent:
    """
    Agent specialized in parsing IMDS supplier quote PDFs.

    Extracts material composition data and returns structured JSON.
    """

    def __init__(self, claude_client: Optional[anthropic.Anthropic] = None, config: Optional[Dict] = None):
        """
        Initialize the PDF Parser Agent.

        Args:
            claude_client: Anthropic Claude API client (optional, will create if not provided)
            config: Optional configuration dictionary
        """
        self.client = claude_client or self._create_claude_client()
        self.config = config or {}
        self.system_prompt = self._load_system_prompt()

    def _create_claude_client(self) -> anthropic.Anthropic:
        """Create Claude client using API key from environment."""
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY not found in environment. "
                "Please set it in your .env file or environment variables."
            )
        return anthropic.Anthropic(api_key=api_key)

    def _load_system_prompt(self) -> str:
        """Load system prompt from file or return default."""
        prompt_path = Path(__file__).parent.parent / "prompts" / "parser_prompt.txt"

        try:
            with open(prompt_path, 'r') as f:
                return f.read()
        except FileNotFoundError:
            # Fallback prompt if file doesn't exist
            return """You are a PDF Parser Agent that extracts material composition data.
Extract supplier, materials with percentages, and total weight. Return valid JSON."""

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main execution method that parses a PDF and extracts material data.

        Args:
            input_data: Dictionary with 'pdf_path' key

        Returns:
            Dictionary containing:
                - success: bool
                - data: extracted material composition data
                - error: error message (if failed)

        Example:
            >>> agent = PDFParserAgent()
            >>> result = agent.execute({"pdf_path": "quote.pdf"})
            >>> print(result['data']['materials'])
        """
        # 1. Validate input
        try:
            self._validate_input(input_data)
        except ValueError as e:
            return self._handle_error(e)

        pdf_path = input_data['pdf_path']

        # 2. Extract PDF content
        try:
            pdf_content = format_pdf_content(pdf_path)
        except Exception as e:
            return self._handle_error(
                Exception(f"Failed to extract PDF content: {str(e)}")
            )

        # 3. Call Claude to interpret and structure the data
        try:
            response = self.client.messages.create(
                model=self.config.get('model', os.getenv('CLAUDE_MODEL', 'claude-haiku-4-5-20251001')),
                max_tokens=4096,
                system=self.system_prompt,
                messages=[
                    {
                        "role": "user",
                        "content": f"""Please extract material composition data from this PDF content.

PDF Content:
{pdf_content}

Return only valid JSON matching the specified output format. No other text."""
                    }
                ]
            )

            # 4. Process response
            result = self._process_response(response)

            # 5. Validate output
            self._validate_output(result)

            return {
                "success": True,
                "data": result,
                "pdf_path": pdf_path
            }

        except Exception as e:
            return self._handle_error(e)

    def _validate_input(self, input_data: Dict[str, Any]) -> None:
        """
        Validate input format and completeness.

        Args:
            input_data: Input dictionary to validate

        Raises:
            ValueError: If validation fails
        """
        if not isinstance(input_data, dict):
            raise ValueError("Input must be a dictionary")

        if 'pdf_path' not in input_data:
            raise ValueError("Missing required field: 'pdf_path'")

        pdf_path = input_data['pdf_path']

        if not validate_pdf_exists(pdf_path):
            raise ValueError(f"PDF file not found or not readable: {pdf_path}")

    def _process_response(self, response) -> Dict[str, Any]:
        """
        Process Claude's response and extract JSON data.

        Args:
            response: Claude API response object

        Returns:
            Parsed JSON data

        Raises:
            ValueError: If response doesn't contain valid JSON
        """
        # Extract text from response
        if hasattr(response, 'content') and len(response.content) > 0:
            text_content = response.content[0].text
        else:
            raise ValueError("Empty response from Claude")

        # Try to parse JSON
        try:
            # Handle cases where Claude might wrap JSON in code blocks
            text_content = text_content.strip()

            # Remove markdown code blocks if present
            if text_content.startswith('```'):
                lines = text_content.split('\n')
                # Remove first and last lines (```)
                text_content = '\n'.join(lines[1:-1])
                # Remove "json" if present after opening ```
                if text_content.startswith('json'):
                    text_content = text_content[4:].strip()

            data = json.loads(text_content)
            return data

        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse JSON from Claude response: {str(e)}\nContent: {text_content[:200]}")

    def _validate_output(self, data: Dict[str, Any]) -> None:
        """
        Validate the extracted data structure.

        Args:
            data: Extracted data to validate

        Raises:
            ValueError: If validation fails
        """
        # Check required fields
        if 'materials' not in data:
            raise ValueError("Output missing 'materials' field")

        if not isinstance(data['materials'], list):
            raise ValueError("'materials' must be a list")

        # Validate each material
        for i, material in enumerate(data['materials']):
            if 'name' not in material:
                raise ValueError(f"Material {i} missing 'name' field")
            if 'percentage' not in material:
                raise ValueError(f"Material {i} missing 'percentage' field")

            # Check percentage is numeric
            if not isinstance(material['percentage'], (int, float)):
                raise ValueError(f"Material {i} percentage must be numeric, got {type(material['percentage'])}")

        # Warn if percentages don't sum to ~100
        total_pct = sum(m['percentage'] for m in data['materials'])
        if abs(total_pct - 100) > 1:  # Allow 1% tolerance
            if 'warnings' not in data:
                data['warnings'] = []
            data['warnings'].append(f"Percentages sum to {total_pct}%, expected 100%")

    def _handle_error(self, error: Exception) -> Dict[str, Any]:
        """
        Graceful error handling with logging.

        Args:
            error: The exception that occurred

        Returns:
            Error response dictionary
        """
        error_msg = str(error)
        print(f"[ERROR] Error in {self.__class__.__name__}: {error_msg}")

        return {
            "success": False,
            "error": error_msg,
            "agent": self.__class__.__name__
        }


def main():
    """Quick test of the parser agent."""
    import sys
    from dotenv import load_dotenv

    # Load environment variables
    load_dotenv()

    if len(sys.argv) < 2:
        print("Usage: python parser_agent.py <pdf_path>")
        sys.exit(1)

    pdf_path = sys.argv[1]

    # Create and run agent
    agent = PDFParserAgent()
    result = agent.execute({"pdf_path": pdf_path})

    # Print result
    print("\n" + "="*60)
    if result['success']:
        print("✅ PDF PARSING SUCCESSFUL")
        print("="*60)
        print(json.dumps(result['data'], indent=2))
    else:
        print("❌ PDF PARSING FAILED")
        print("="*60)
        print(f"Error: {result['error']}")


if __name__ == "__main__":
    main()
