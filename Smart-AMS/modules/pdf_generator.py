# pdf_generator.py




import os
import datetime
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import boto3

BUCKET_NAME = "smartagrisys"  # Replace with your S3 bucket
s3 = boto3.client("s3")


def generate_pdf_for_farmer(farmer):
    """Creates/updates single PDF per farmer, appends new data each time."""
    pdf_folder = "pdf_receipts"
    os.makedirs(pdf_folder, exist_ok=True)
    pdf_filename = f"{farmer.farmer_id}.pdf"
    pdf_path = os.path.join(pdf_folder, pdf_filename)

    # If PDF exists, append new page
    c = canvas.Canvas(pdf_path, pagesize=A4)
    width, height = A4
    y = height - 50

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, f"Farmer Report: {farmer.name}")
    y -= 30
    c.setFont("Helvetica", 12)
    c.drawString(50, y, f"Farmer ID: {farmer.farmer_id}")
    y -= 20
    c.drawString(50, y, f"Farm Type: {farmer.farm_type}")
    y -= 30

    # Image
    if farmer.image_path and os.path.exists(farmer.image_path):
        try:
            c.drawImage(farmer.image_path, 50, y-100, width=150, height=100)
            y -= 120
        except:
            pass

    # Observations
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Observations:")
    y -= 20
    for obs in getattr(farmer, "observations", []):
        c.setFont("Helvetica", 12)
        c.drawString(60, y, f"- {obs}")
        y -= 15

    # Tasks
    c.setFont("Helvetica-Bold", 14)
    y -= 10
    c.drawString(50, y, "Tasks:")
    y -= 20
    for t in getattr(farmer, "current_tasks", []):
        c.setFont("Helvetica", 12)
        c.drawString(60, y, f"- {t.description} (Target: {t.target_date})")
        y -= 15

    # Transactions
    c.setFont("Helvetica-Bold", 14)
    y -= 10
    c.drawString(50, y, "Transactions:")
    y -= 20
    for txn in getattr(farmer, "transactions", []):
        c.setFont("Helvetica", 12)
        c.drawString(60, y, f"- {txn.txn_id}: {txn.service_type} - ${txn.amount:.2f} ({txn.date})")
        y -= 15

    c.save()

    # Upload to S3
    s3.upload_file(pdf_path, BUCKET_NAME, pdf_filename)
    s3_url = f"https://{BUCKET_NAME}.s3.amazonaws.com/{pdf_filename}"
    return s3_url
