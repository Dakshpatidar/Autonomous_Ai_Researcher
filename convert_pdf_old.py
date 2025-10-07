import asyncio
import os
from pyppeteer import launch

async def html_to_pdf(input_txt, output_pdf):
    # Read the content of your .txt file
    with open(input_txt, "r") as f:
        text = f.read()

    # Convert text to a basic HTML structure
    html_content = f"""
    <html>
    <head>
        <meta charset="utf-8">
        <title>Research Report</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 40px;
                line-height: 1.6;
                white-space: pre-wrap;
            }}
        </style>
    </head>
    <body>
        <h1>Research Report</h1>
        <pre>{text}</pre>
    </body>
    </html>
    """

    # Save HTML temporarily
    temp_html = "temp_report.html"
    with open(temp_html, "w", encoding="utf-8") as f:
        f.write(html_content)

    # Convert HTML → PDF using pyppeteer
    browser = await launch(headless=True, args=['--no-sandbox'])
    page = await browser.newPage()
    file_url = f'file://{os.path.abspath(temp_html)}'
    await page.goto(file_url, {'waitUntil': 'load'})
    await page.pdf({'path': output_pdf, 'format': 'A4'})
    await browser.close()

    print(f"✅ PDF successfully saved as {output_pdf}")

# Run the conversion
if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(
        html_to_pdf("Research_Report.txt", "Research_Report.pdf")
    )

