# Title: Email Automation
# Fetch the webpage
# Parse HTML
# Target a specific element or page
# Extract data and place timestamps
# Analyze data
# Email to customer

import sys
import os
import requests
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv
from datetime import datetime
from bs4 import BeautifulSoup

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

url = "https://webscraper.io/test-sites/e-commerce/allinone"
page = requests.get(url)
soup = BeautifulSoup(page.content, "html.parser")

prices = soup.find_all("span", itemprop="price")

now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

report = f"Price Report - {now}\n"
for price in prices:
    report += price.text.strip() + "\n"
print(report)

msg = MIMEText(report)
msg["Subject"] = "Daily Price Report"
msg["From"] = EMAIL_ADDRESS
msg["To"] = EMAIL_ADDRESS

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
    smtp.sendmail(EMAIL_ADDRESS, EMAIL_ADDRESS, msg.as_string())
    print("Email sent successfully.")