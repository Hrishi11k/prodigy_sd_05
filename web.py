import urllib.request
from html.parser import HTMLParser
import csv

# URL of the website to scrape
url = "http://books.toscrape.com/catalogue/category/books_1/index.html"

# Fetch the page
response = urllib.request.urlopen(url)
html = response.read().decode()

# Create a custom HTML parser
class MyParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.in_price = False
        self.in_rating = False
        self.names = []
        self.prices = []
        self.ratings = []
    
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h3":
            self.in_title = True
        if tag == "p" and "class" in attrs:
            if "price_color" in attrs["class"]:
                self.in_price = True
            if any(r in attrs["class"] for r in ["One","Two","Three","Four","Five"]):
                self.in_rating = True
                self.ratings.append(attrs["class"][1])
    
    def handle_data(self, data):
        if self.in_title:
            self.names.append(data.strip())
            self.in_title = False
        if self.in_price:
            self.prices.append(data.strip())
            self.in_price = False

# Parse the HTML
parser = MyParser()
parser.feed(html)

# Write data to CSV
with open("products.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Price", "Rating"])
    for i in range(len(parser.names)):
        rating = parser.ratings[i] if i < len(parser.ratings) else "N/A"
        writer.writerow([parser.names[i], parser.prices[i], rating])

print("Scraping complete! Data saved to products.csv")
