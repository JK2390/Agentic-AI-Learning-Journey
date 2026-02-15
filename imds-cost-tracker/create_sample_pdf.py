"""
Quick utility to convert the sample IMDS text file to PDF for testing.
Requires reportlab: pip install reportlab
"""

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

def create_sample_pdf():
    """Convert sample IMDS text to PDF."""

    # Read the text file
    with open('data/input/sample_imds_quote.txt', 'r', encoding='utf-8') as f:
        content = f.read()

    # Create PDF
    pdf_path = 'data/input/sample_imds_quote.pdf'
    c = canvas.Canvas(pdf_path, pagesize=letter)
    width, height = letter

    # Set up text
    c.setFont("Courier", 9)  # Monospace font for alignment

    # Split content into lines
    lines = content.split('\n')

    # Starting position
    y_position = height - 0.5 * inch
    line_height = 11

    for line in lines:
        # Check if we need a new page
        if y_position < 0.5 * inch:
            c.showPage()
            c.setFont("Courier", 9)
            y_position = height - 0.5 * inch

        # Draw the line (truncate if too long)
        if len(line) > 100:
            line = line[:97] + '...'

        c.drawString(0.5 * inch, y_position, line)
        y_position -= line_height

    c.save()
    print(f"[OK] PDF created successfully: {pdf_path}")
    print(f"     You can now test with: python src/main.py --pdf {pdf_path}")

if __name__ == "__main__":
    try:
        create_sample_pdf()
    except ImportError:
        print("[ERROR] reportlab not installed")
        print("        Install with: pip install reportlab")
        print("\n   OR manually convert the text file:")
        print("   1. Open data/input/sample_imds_quote.txt")
        print("   2. Print to PDF (or use an online converter)")
        print("   3. Save as data/input/sample_imds_quote.pdf")
