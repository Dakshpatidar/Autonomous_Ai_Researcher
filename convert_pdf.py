import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import datetime

LOG_FILE = "automation_log.txt"
PROCESSED_FOLDER = "processed_data"
PDF_FILE = "Research_Report.pdf"

os.makedirs(PROCESSED_FOLDER, exist_ok=True)


def log_event(message):
    """Log messages with timestamp"""
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    full_message = f"{timestamp} {message}"
    print(full_message)
    with open(LOG_FILE, "a") as f:
        f.write(full_message + "\n")


def convert_to_pdf(input_txt_path="processed_data/Research_Report.txt"):
    """Convert text report into a clean, formatted PDF file"""
    if not os.path.exists(input_txt_path):
        log_event("⚠️ Research_Report.txt not found. PDF not created.")
        return None

    try:
        output_pdf_path = os.path.join(PROCESSED_FOLDER, PDF_FILE)
        c = canvas.Canvas(output_pdf_path, pagesize=letter)
        width, height = letter
        y = height - 50  # Start position from top

        with open(input_txt_path, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    y -= 15
                    continue

                if y < 50:  # If near bottom, create new page
                    c.showPage()
                    y = height - 50

                c.drawString(50, y, line)
                y -= 15  # Move down for next line

        c.save()
        log_event(f"✅ PDF generated successfully at {output_pdf_path}")
        return output_pdf_path

    except Exception as e:
        log_event(f"❌ Error generating PDF: {e}")
        return None

