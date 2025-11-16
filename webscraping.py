import requests
import re

# Fetch the HTML content of the webpage
url = "https://books.toscrape.com/"
response = requests.get(url)
html_content = response.text

# Extract the prices using regular expressions
price_pattern = r"\£(\d+\.\d+)"
prices = re.findall(price_pattern, html_content)

# Print the prices

for price in prices:
    print(price)