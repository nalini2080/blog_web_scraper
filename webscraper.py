from bs4 import BeautifulSoup 
from selenium import webdriver
import requests

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def scrapeBlogs():
    pageToScrape = requests.get("https://www.tapaway.com.au/blog") #link to page you want to scrape
    soup = BeautifulSoup(pageToScrape.text, "html.parser") #html is the elements we are looking for
    authors = soup.find_all('span', attrs={'class':'tQ0Q1A'})
    titles = soup.find_all('h2', attrs={'class':'bD0vt9 KNiaIk'})
    views = soup.find_all('span', attrs={'class':'eYQJQu'})
    # print('<span aria-hidden="true" class="eYQJQu">154</span>' in pageToScrape.text)
    # for author in authors:
    #     print(author.text)
    # for title in titles:
    #     print(title.text)
    for author, title in zip(authors, titles):
        print(author.text + " - " + title.text)
    # for view, title in zip(views, titles):
    #     print(title.text + " - Views: " + view.text)

def viewScrape():
    driver = webdriver.Chrome()
    driver.get("https://www.tapaway.com.au/blog")

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "span[data-hook='view-count-compact']"))
    )

    soup = BeautifulSoup(driver.page_source, "html.parser")

    titles = soup.find_all('h2', attrs={'class': 'bD0vt9 KNiaIk'})

    for title_el in titles:
        title_text = title_el.text.strip()

        # walk up parents looking for one that also contains a view-count span
        view_span = None
        parent = title_el.parent
        for _ in range(8):  # limit how far up we search
            if parent is None:
                break
            view_container = parent.find('span', attrs={'data-hook': 'view-count-compact'})
            if view_container:
                view_span = view_container.find('span', attrs={'aria-hidden': 'true'})
                break
            parent = parent.parent

        view_count = view_span.text.strip() if view_span else "N/A"
        print(f"{title_text} - Views: {view_count}")

    driver.quit()

scrapeBlogs()
viewScrape()