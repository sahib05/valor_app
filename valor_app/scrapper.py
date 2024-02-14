from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import sys
from flask import Flask, request, jsonify


app = Flask(__name__)

@app.route('/scrape', methods=['GET'])
def scrape_url(url):
    chrome_options = Options()
    chrome_options.add_argument('--headless')  # Run Chrome in headless mode
    chrome_options.add_argument('--no-sandbox')  # Bypass OS security model
    chrome_options.add_argument('--disable-dev-shm-usage')  # Overcome limited resources problem

    # Path to Chromedriver executable (must be available in the container)
    driver = webdriver.Chrome(options=chrome_options)

    try:
        driver.get(url)
        html_content = driver.page_source
        return html_content
    finally:
        driver.quit()

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python scrapper.py <URL>")
        sys.exit(1)
    
    url = sys.argv[1]
    html_response = scrape_url(url)
    print(html_response)

if __name__ == '__main__':
    app.run(debug=True)
