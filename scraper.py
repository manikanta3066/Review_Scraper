import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import sys

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.9"
}

OUTPUT_FILE = "reviews.json"


def parse_date(date_str):
    try:
        return datetime.fromisoformat(date_str[:10])
    except:
        return None


def scrape_capterra(company_name, start_date, end_date):
    reviews = []
    page = 1
    base_url = f"https://www.capterra.com/software/{company_name}"

    while True:
        url = f"{base_url}?page={page}"
        try:
            response = requests.get(url, headers=HEADERS, timeout=10)
            if response.status_code != 200:
                break

            soup = BeautifulSoup(response.text, "html.parser")
            review_blocks = soup.find_all("div", class_="review")

            if not review_blocks:
                break

            for block in review_blocks:
                title_tag = block.find("h3") or block.find("h4")
                title = title_tag.get_text(strip=True) if title_tag else "N/A"

                desc_tag = block.find("p")
                description = desc_tag.get_text(strip=True) if desc_tag else "N/A"

                rating_tag = block.find("span", class_="rating")
                rating = rating_tag.get_text(strip=True) if rating_tag else "N/A"

                date_tag = block.find("time")
                date_text = date_tag.get("datetime", "") if date_tag else ""

                review_date = parse_date(date_text)
                if not review_date:
                    continue

                if start_date <= review_date <= end_date:
                    reviews.append({
                        "title": title,
                        "description": description,
                        "date": review_date.strftime("%Y-%m-%d"),
                        "rating": rating,
                        "source": "Capterra"
                    })

            page += 1

        except:
            break

    return reviews


def scrape_g2(company_name, start_date, end_date):
    return []


def scrape_reviews(company_name, start_date, end_date, source):
    try:
        start_date = datetime.strptime(start_date, "%Y-%m-%d")
        end_date = datetime.strptime(end_date, "%Y-%m-%d")
    except:
        sys.exit(1)

    if source == "capterra":
        all_reviews = scrape_capterra(company_name, start_date, end_date)
    elif source == "g2":
        all_reviews = scrape_g2(company_name, start_date, end_date)
    else:
        sys.exit(1)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_reviews, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    company_name = input("Enter company identifier (example: 1048447/mybiz): ").strip()
    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date = input("Enter end date (YYYY-MM-DD): ").strip()
    source = input("Enter source (capterra/g2): ").strip().lower()

    scrape_reviews(company_name, start_date, end_date, source)
