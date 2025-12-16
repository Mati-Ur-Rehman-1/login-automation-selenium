import time
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

options = uc.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = uc.Chrome(options=options)

driver.get("https://www.google.com")
time.sleep(2)

box = driver.find_element(By.NAME, "q")
time.sleep(1)
box.send_keys("vulms")
time.sleep(2)
box.send_keys(Keys.ENTER)
time.sleep(2)
driver.find_element(By.XPATH,"/html/body/div[3]/div/div[12]/div/div[2]/div[2]/div/div/div[1]/div/div/div/div/div/div/div/div[1]/div/span/a/div/div").click()
time.sleep(2)
box= driver.find_element(By.XPATH,"/html/body/div[1]/div/div[1]/div/form/div[3]/div/div[2]/div[2]/div[1]/input")
box.send_keys("xxxxxxxx")
time.sleep(2)
box= driver.find_element(By.XPATH,"/html/body/div[1]/div/div[1]/div/form/div[3]/div/div[2]/div[2]/div[2]/div[1]/input")
box.send_keys("xxxxxxxx")
time.sleep(2)
driver.find_element(By.XPATH,"/html/body/div[1]/div/div[1]/div/form/div[3]/div/div[2]/div[2]/div[3]/input").click()
time.sleep(2)
driver.find_element(By.XPATH,"/html/body/form/div[2]/div/div[3]/div[2]/div[3]/div[1]/div/div[4]/div/a/div").click()
time.sleep(3)
driver.find_element(By.XPATH,"/html/body/form/div[3]/div/div[3]/div/div[3]/div[1]/div[2]/div/div[2]/div/div/div/table/tbody/tr/td/div/div[6]/div[1]").click()
time.sleep(2)
driver.find_element(By.XPATH,"/html/body/form/div[3]/div/div[3]/div/div[3]/div[1]/div[2]/div/div[2]/div/div/div/table/tbody/tr/td/div/div[6]/div[2]/div/div/div[16]/div/div[1]/div[2]/a").click()
time.sleep(2)
driver.find_element(By.XPATH,"/html/body/form/div[2]/div/div[6]/div[2]/div/div/div/div[2]/div[1]/div/ul/li[2]/a").click()
input("Press Enter to exit...")