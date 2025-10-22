from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

navegador = webdriver.Edge()

navegador.get("https://books.toscrape.com/")

time.sleep(5)

nomeLivro = navegador.find_element(By.CSS_SELECTOR, "article h3 a").get_attribute("title")

print(nomeLivro)

time.sleep(5)

