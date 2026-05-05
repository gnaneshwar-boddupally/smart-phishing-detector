from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time
import os

def capture(url):

    base_path = os.path.dirname(os.path.abspath(__file__))
    save_path = os.path.join(base_path, "test.png")

    options = Options()
    options.add_argument("--headless")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    try:
        driver.get(url)
        time.sleep(3)

        driver.save_screenshot(save_path)
        print("Screenshot saved at:", save_path)

    except Exception as e:
        print("Capture error:", e)

    finally:
        driver.quit()