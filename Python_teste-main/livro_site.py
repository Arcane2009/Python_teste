from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

navegador = webdriver.Edge()

navegador.get("https://books.toscrape.com/")

time.sleep(5)

nomeLivro = navegador.find_element(By.TAG_NAME, "h3")
nomeLivro = h3.find_element(By.TAG_NAME, "a")
print(nomeLivro)

time.sleep(5)