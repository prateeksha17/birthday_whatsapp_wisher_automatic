from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_argument("--user-data-dir=C:/whatsapp_session")  # saves your login here

driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.get("https://web.whatsapp.com")

print("👉 Scan the QR code in the browser window...")
print("⏳ Waiting 60 seconds for you to scan...")
time.sleep(60)

print("✅ Login saved! Close this window now.")
driver.quit()

