from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

navegador = webdriver.Edge()

navegador.get("https://youtube.com/")

time.sleep(5)

campo = navegador.find_element(By.NAME, "search_query")

campo.send_keys("Cult of The Lamb")
campo.send_keys(Keys.ENTER)

time.sleep(5)

Video1 = navegador.find_element(By.ID, "video-title")
Video1.click()

time.sleep(20)