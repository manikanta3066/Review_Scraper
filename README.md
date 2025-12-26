Review Scraper – Python

This project is a simple Python-based review scraper created for learning and assignment purposes.
It demonstrates how to fetch a web page, extract review-related information, and store the data in JSON format.

The focus of this project is on clarity, correctness, and safe error handling, not aggressive scraping.

⸻

What This Project Does

The script performs the following steps:
	1.	Sends an HTTP request to a website
	2.	Reads and parses the HTML content
	3.	Identifies review sections on the page
	4.	Extracts review details such as:
	•	Title
	•	Description
	•	Date
	•	Rating
	5.	Saves the extracted data into a JSON file

⸻

Technologies Used
	•	Python 3
	•	requests
	•	beautifulsoup4
	•	JSON (built-in Python module)

⸻

Quick Start

Step 1: Install Dependencies

Make sure Python is installed, then run:

pip install requests beautifulsoup4


⸻

Step 2: Run the Script

python scraper.py


⸻

Step 3: View Output

After execution, the script generates a file named:

reviews.json

This file contains the extracted reviews in JSON format.

⸻

Sample Output

[
  {
    "title": "Great software",
    "description": "Easy to use and reliable",
    "date": "2024-03-15",
    "rating": "4.5"
  }
]

If the website blocks automated access, the output will be an empty array:

[]


⸻

Important Note on HTTP 403 (Bot Protection)

Some modern websites, especially review platforms, implement bot protection mechanisms to prevent automated scraping.

When this script accesses such websites, the server may respond with:

HTTP 403 Forbidden

This means:
	•	The request was intentionally blocked by the website
	•	The script is functioning correctly
	•	No application crash occurs

This project handles the situation gracefully by logging the error and continuing execution.
In real-world applications, browser automation tools (such as Selenium) or official APIs would be required to bypass such restrictions.

⸻

Customization

Change the Target Website

Edit the URL in scraper.py:

WEBSITE_URL = "https://your-website-here.com"


⸻

Change the Output File Name

OUTPUT_FILE = "my_reviews.json"


⸻

Code Flow Explanation

# Send request to website
response = requests.get(WEBSITE_URL, headers=HEADERS)

# Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Find review blocks
review_blocks = soup.find_all("div", class_="review")

# Extract review data
title = review.find("h3").get_text(strip=True)

# Write data to JSON file
json.dump(data, file)

Each step is intentionally kept simple so beginners can easily understand and modify the code.

⸻

Troubleshooting

ModuleNotFoundError

Install dependencies using:

pip install requests beautifulsoup4


⸻

No Reviews Found

Possible reasons:
	•	The website blocked automated requests (HTTP 403)
	•	The HTML structure of the site has changed
	•	CSS selectors need to be updated

⸻

Network Issues
	•	Check internet connectivity
	•	Increase the request timeout in the code

⸻

Project Structure

Pulse/
├── scraper.py
├── requirements.txt
├── README.md
└── reviews.json


⸻

Learning Outcomes

This project helps beginners understand:
	•	HTTP requests in Python
	•	HTML parsing with BeautifulSoup
	•	Data extraction using CSS selectors
	•	Writing structured JSON files
	•	Basic error handling
	•	File input and output

⸻