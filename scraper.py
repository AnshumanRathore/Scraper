import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def scrape_quotes():
    # 1. Target URL define karein
    base_url = "http://quotes.toscrape.com"
    
    # Headers add karein taaki hum browser ki tarah dikhein
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    # Data store karne ke liye list
    quotes_data = []

    print("Scraping start ho raha hai...")

    # Hum pehle page ko scrape karenge
    response = requests.get(base_url, headers=headers)
    
    # Check karein agar website open hui ya nahi (Status code 200 matlab OK)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # HTML elements ko find karein (Inspect Element karke class name dhundein)
        quotes = soup.find_all('div', class_='quote')

        for quote in quotes:
            text = quote.find('span', class_='text').text
            author = quote.find('small', class_='author').text
            tags = [tag.text for tag in quote.find_all('a', class_='tag')]

            # Dictionary banakar list mein add karein
            quotes_data.append({
                'Quote': text,
                'Author': author,
                'Tags': ", ".join(tags) # Tags ko comma se join karein
            })
            
        print(f"Success! {len(quotes_data)} quotes mile.")
    else:
        print("Website load nahi hui.")

    # 2. Data ko CSV file mein save karein
    df = pd.DataFrame(quotes_data)
    df.to_csv('quotes_list.csv', index=False)
    print("Data 'quotes_list.csv' mein save ho gaya hai!")

if __name__ == "__main__":
    scrape_quotes()