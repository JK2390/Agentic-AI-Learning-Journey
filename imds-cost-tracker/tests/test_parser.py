"""
Tests for PDF Parser Agent.

Note: These are basic smoke tests. For production, you'd want more comprehensive tests.
"""

import pytest
import json
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from agents.parser_agent import PDFParserAgent


def test_parser_agent_initialization():
    """Test that parser agent can be initialized."""
    # This will fail if ANTHROPIC_API_KEY is not set, which is expected
    try:
        agent = PDFParserAgent()
        assert agent is not None
        assert agent.system_prompt is not None
    except ValueError:
        # API key not set - expected in test environment
        pytest.skip("ANTHROPIC_API_KEY not configured")


def test_input_validation():
    """Test that input validation works correctly."""
    try:
        agent = PDFParserAgent()

        # Test missing pdf_path
        result = agent.execute({})
        assert result['success'] is False
        assert 'pdf_path' in result['error']

        # Test invalid input type
        result = agent.execute("not a dict")
        assert result['success'] is False

    except ValueError:
        pytest.skip("ANTHROPIC_API_KEY not configured")


def test_validate_output_structure():
    """Test output validation logic."""
    try:
        agent = PDFParserAgent()

        # Valid structure
        valid_data = {
            "materials": [
                {"name": "Aluminum", "percentage": 60},
                {"name": "Copper", "percentage": 40}
            ]
        }
        agent._validate_output(valid_data)  # Should not raise

        # Invalid: missing materials
        with pytest.raises(ValueError):
            agent._validate_output({})

        # Invalid: materials not a list
        with pytest.raises(ValueError):
            agent._validate_output({"materials": "not a list"})

        # Invalid: material missing percentage
        with pytest.raises(ValueError):
            agent._validate_output({
                "materials": [{"name": "Test"}]
            })

    except ValueError:
        pytest.skip("ANTHROPIC_API_KEY not configured")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
