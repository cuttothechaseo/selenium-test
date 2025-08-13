from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

# Configure Chrome options to avoid bot detection
chrome_options = Options()
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option('useAutomationExtension', False)
chrome_options.add_argument("--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

driver = webdriver.Chrome(options=chrome_options)

# Hide webdriver property
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

driver.get("https://www.google.com")

WebDriverWait(driver, 5).until(
    EC.presence_of_element_located((By.CLASS_NAME, "gLFyf"))
)

# Add human-like delay
time.sleep(2)

input_element = driver.find_element(By.CLASS_NAME, "gLFyf")
input_element.clear()

# Type more slowly like a human
search_term = "https://wallstreetai.app/"
for char in search_term:
    input_element.send_keys(char)
    time.sleep(0.1)

time.sleep(1)
input_element.send_keys(Keys.ENTER)

# Wait for search results to load
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "search"))
)

# Try to find and click the wallstreetai.app link
try:
    link = driver.find_element(By.PARTIAL_LINK_TEXT, "wallstreetai.app")
    link.click()
    print("Found and clicked 'wallstreetai.app'")
except:
    try:
        link = driver.find_element(By.PARTIAL_LINK_TEXT, "Wall Street AI")
        link.click() 
        print("Found and clicked 'Wall Street AI'")
    except:
        print("Could not find wallstreetai.app link, clicking first result")
        first_result = driver.find_element(By.CSS_SELECTOR, "h3")
        first_result.click()

time.sleep(10)

driver.quit()