"""
PDF extraction tools for IMDS cost tracker.
Provides utilities for extracting text and tables from PDF documents.
"""

import pdfplumber
from typing import Dict, List, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract all text content from a PDF file.

    Args:
        pdf_path: Path to the PDF file

    Returns:
        Extracted text as a single string

    Raises:
        FileNotFoundError: If PDF file doesn't exist
        Exception: If PDF extraction fails
    """
    try:
        with pdfplumber.open(pdf_path) as pdf:
            text_content = []

            for page_num, page in enumerate(pdf.pages, 1):
                logger.info(f"Extracting text from page {page_num}")
                text = page.extract_text()

                if text:
                    text_content.append(f"--- Page {page_num} ---\n{text}")

            full_text = "\n\n".join(text_content)
            logger.info(f"Extracted {len(full_text)} characters from PDF")

            return full_text

    except FileNotFoundError:
        logger.error(f"PDF file not found: {pdf_path}")
        raise
    except Exception as e:
        logger.error(f"Error extracting text from PDF: {str(e)}")
        raise


def extract_tables_from_pdf(pdf_path: str) -> List[List[List[str]]]:
    """
    Extract all tables from a PDF file.

    Args:
        pdf_path: Path to the PDF file

    Returns:
        List of tables (each table is a list of rows, each row is a list of cells)

    Raises:
        FileNotFoundError: If PDF file doesn't exist
        Exception: If table extraction fails
    """
    try:
        all_tables = []

        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, 1):
                tables = page.extract_tables()

                if tables:
                    logger.info(f"Found {len(tables)} table(s) on page {page_num}")
                    all_tables.extend(tables)

        logger.info(f"Extracted {len(all_tables)} total tables from PDF")
        return all_tables

    except FileNotFoundError:
        logger.error(f"PDF file not found: {pdf_path}")
        raise
    except Exception as e:
        logger.error(f"Error extracting tables from PDF: {str(e)}")
        raise


def format_pdf_content(pdf_path: str) -> str:
    """
    Extract and format all content from a PDF (text and tables).

    Args:
        pdf_path: Path to the PDF file

    Returns:
        Formatted string containing all PDF content

    Raises:
        FileNotFoundError: If PDF file doesn't exist
        Exception: If extraction fails
    """
    try:
        # Extract text
        text_content = extract_text_from_pdf(pdf_path)

        # Extract tables
        tables = extract_tables_from_pdf(pdf_path)

        # Format output
        formatted = f"=== PDF TEXT CONTENT ===\n\n{text_content}\n\n"

        if tables:
            formatted += "=== PDF TABLES ===\n\n"
            for i, table in enumerate(tables, 1):
                formatted += f"Table {i}:\n"
                for row in table:
                    formatted += " | ".join(str(cell) if cell else "" for cell in row) + "\n"
                formatted += "\n"

        return formatted

    except Exception as e:
        logger.error(f"Error formatting PDF content: {str(e)}")
        raise


def validate_pdf_exists(pdf_path: str) -> bool:
    """
    Check if a PDF file exists and is readable.

    Args:
        pdf_path: Path to the PDF file

    Returns:
        True if file exists and is readable, False otherwise
    """
    try:
        import os
        if not os.path.exists(pdf_path):
            return False

        if not pdf_path.lower().endswith('.pdf'):
            logger.warning(f"File does not have .pdf extension: {pdf_path}")
            return False

        # Try to open it
        with pdfplumber.open(pdf_path) as pdf:
            _ = pdf.pages  # Access pages to verify it's readable

        return True

    except Exception as e:
        logger.error(f"PDF validation failed: {str(e)}")
        return False
