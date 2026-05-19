# Email Automation

## Description:
In this project, python is tracking the price of all the products in the All-in-One website and when it occurred using date and time stamps. The results will be emailed to a customer or a designated email. The link to the site is:   https://webscraper.io/test-sites/e-commerce/allinone

## Requirements:
- Python 3
- requests library
- beautifulsoup4 library
- dotenv library

# Installation:
Install the required dependencies using pip:  
- pip install requests beautifulsoup4
- pip install python-dotenv

## Setup
Create a '.env' file in the project folder with the following:
EMAIL_ADDRESS=yourgmail@gmail.com
EMAIL_PASSWORD=your_app_password

## How to run:  
After installation, navigate to the project folder and run the command below.

## Commands
python3 email_automation.py

## Current Limitations
- Email recipient is hardcoded to sender
- Tracks all products, not a specific one

## Future Improvements
- Schedule script to run automatically every day

## Output
- Each time the script runs it gathers the prices from the site and email them after that

## Acknowledgements
Built with guidance and assistance from Claude Ai.