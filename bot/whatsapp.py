from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time

from bot.ai import generate_reply

running = False


def start_bot(mode="casual"):
    global running
    running = True

    print("Bot started...")

    options = Options()
    options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.get("https://web.whatsapp.com/")
    print("Scan QR Code...")
    time.sleep(15)

    last_message = ""

    while running:
        try:
            messages = driver.find_elements(
                By.XPATH,
                '//div[contains(@class,"message-in")]//span[@dir="ltr"]'
            )

            if messages:
                latest_msg = messages[-1].text

                if latest_msg != last_message:
                    print("New message:", latest_msg)

                    reply = generate_reply(latest_msg, mode)

                    input_box = driver.find_element(
                        By.XPATH,
                        '//div[@contenteditable="true"][@data-tab="10"]'
                    )

                    input_box.click()
                    input_box.send_keys(reply)
                    input_box.send_keys(Keys.ENTER)

                    with open("chat_log.txt", "a", encoding="utf-8") as f:
                        f.write(f"User: {latest_msg}\n")
                        f.write(f"Bot: {reply}\n\n")

                    last_message = latest_msg

            time.sleep(2)

        except Exception as e:
            print("Error:", e)
            time.sleep(2)


def stop_bot():
    global running
    running = False
    print("Bot stopped.")