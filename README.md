## Liputan6 News Scraper

A simple Python script to scrape **popular news headlines** from [Liputan6.com](https://www.liputan6.com), including details like author, last updated time, and article content.  
The collected data will be saved into an **Excel file** for easy access.

##  Features
- Scrapes the **most popular news headlines** from Liputan6.com homepage.  
- Extracts each article's:
  -  Title  
  -  Link  
  -  Author  
  -  Last Updated Time  
  -  Content  
- Saves the results into an Excel file: **`Liputan6_News.xlsx`**  

##  Requirements
- Python 3.8+
- [requests](https://pypi.org/project/requests/)
- [beautifulsoup4](https://pypi.org/project/beautifulsoup4/)
- [pandas](https://pypi.org/project/pandas/)

Install all dependencies:
```bash
pip install requests beautifulsoup4 pandas
Usage
Run the scraper:

bash
Copy code
python main.py
Output:

Scraped news will be printed on the console (with author, time, and content).
Headlines will be saved in Excel: Liputan6_News.xlsx in the current directory.

How It Works
Fetch HTML → Retrieves homepage using a custom User-Agent.
Parse Headlines → Extracts the list of popular news titles and links.
Parse Article Details → Fetches each article’s page for:
Author
Last updated time
Full content
Save to Excel → Stores all scraped headlines into an Excel file.

Notes
This scraper may break if Liputan6.com changes its HTML structure.
Only the headlines are saved into Excel; full details are printed to the console.

License
This project is for educational purposes only.
Please respect Liputan6.com’s terms of service.