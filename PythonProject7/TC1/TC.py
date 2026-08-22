import time
import re
import email
from datetime import datetime

import ost
from bs4 import BeautifulSoup, element
from imapclient import IMAPClient

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



# ==========================
# Configuration
# ==========================

URL = "https://qa.dylit.info/login"

EMAIL = "ishan1999gupta+6@gmail.com"
APP_PASSWORD = "YOUR_GMAIL_APP_PASSWORD"

wait_time = 30

timestamp = datetime.now().strftime("%d%m%Y_%H%M%S")

presence_heading = f"Automation Presence {timestamp}"
presence_description = "Presence created using Selenium Automation."


# ==========================
# Fetch OTP
# ==========================

def fetch_otp():
    with IMAPClient("imap.gmail.com") as client:

        client.login(EMAIL, APP_PASSWORD)
        client.select_folder("INBOX")

        messages = client.search(
            ["UNSEEN", "FROM", "no-reply@dylit.info"]
        )

        if not messages:
            return None

        latest = messages[-1]

        raw = client.fetch(
            latest,
            ["RFC822"]
        )[latest][b"RFC822"]

        message = email.message_from_bytes(raw)

        body = ""

        if message.is_multipart():
            for part in message.walk():
                if part.get_content_type() == "text/html":
                    body = BeautifulSoup(
                        part.get_payload(decode=True).decode(),
                        "html.parser"
                    ).get_text()
                    break

        otp = re.search(r"\b\d{6}\b", body)

        return otp.group() if otp else None


# ==========================
# Launch Browser
# ==========================

driver = webdriver.Edge()

wait = WebDriverWait(driver, wait_time)

driver.maximize_window()

driver.get(URL)


try:

    # Login

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//input[@placeholder='eg. xyz@gmail.com']")
        )
    ).send_keys(EMAIL)

    driver.find_element(
        By.XPATH,
        "//button[normalize-space()='Log in']"
    ).click()

    print("Waiting for OTP...")



    # otp = fetch_otp()

    # if not otp:
    #     raise Exception("OTP Not Found")

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//input[@placeholder='_ _ _ _ _ _']")
        )
    ).click()
    time.sleep (20)

    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Verify']")
        )
    ).click()

    print("Login Successful")
    time.sleep (5)


    # Create Presence

    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//img[@alt='Create Presence']")
        )
    ).click()
    time.sleep (7)

    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//span[normalize-space()='Build it Yourself']")
        )
    ).click()
    time.sleep (2)
    # Wait until the dropdown is visible

    dropdown = wait.until (
        EC.element_to_be_clickable (
            (By.XPATH, "//div[@class='Dropdown-Input-Container css-n9qnu9']")
        )
    )
    dropdown.click ()

    # Click the option
    option = wait.until (
        EC.element_to_be_clickable (
            (By.XPATH, "//div[contains(text(),'Beauty')]")
        )
    )
    option.click ()
    time.sleep (3)
    # Heading

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//input[@placeholder='Theme or topic of YOUR Presence']")
        )
    ).send_keys(presence_heading)
    time.sleep (3)

    driver.execute_script("window.scrollBy(0, 700);")
    # scroll= driver.find_element(By.XPATH,"//div[@role='toolbar']")
    # driver.execute_script("arguments[0].scrollIntoView();",scroll)




    # Description

    # iframe = wait.until(
    #     EC.presence_of_element_located(
    #         (By.XPATH, "//html//head")
    #     )
    # )send_keys(presence_heading)
    #
    # driver.switch_to.frame(iframe)

    iframe = wait.until (
        EC.presence_of_element_located (
            (By.XPATH, "//iframe[contains(@id,'tiny-react')]")
        )
    )

    driver.switch_to.frame (iframe)

    editor = wait.until (
        EC.visibility_of_element_located ((By.TAG_NAME, "body"))
    )

    editor.click ()
    editor.send_keys (presence_description)

    driver.switch_to.default_content ()

    time.sleep (2)

    # driver.switch_to.default_content()
    # Publish Presence

    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Publish']")
        )
    ).click()
    time.sleep (10)
    # channel

    wait.until (
        EC.visibility_of_element_located (
            (By.XPATH, "//input[@placeholder='Provide Channel name upto 30 characters']")
        )
    ).send_keys (presence_heading)
    time.sleep (3)

    # Locate the channel description iframe
    iframe = wait.until (
        EC.presence_of_element_located (
            (By.XPATH, "//iframe[contains(@id,'tiny-react')]")
        )
    )

    driver.switch_to.frame (iframe)

    editor = wait.until (
        EC.visibility_of_element_located ((By.TAG_NAME, "body"))
    )

    editor.click ()
    editor.send_keys (presence_description)

    driver.switch_to.default_content ()

    #
    time.sleep (2)

    wait.until (
        EC.element_to_be_clickable (
            (By.XPATH, "//button[normalize-space()='Publish']")
        )
    ).click ()
    time.sleep (5)

    #post creation

    # wait.until (
    #     EC.element_to_be_clickable (
    #         (By.XPATH, "//button[normalize-space()='Post']")
    #     )
    # ).click ()
    # time.sleep (2)
    # # driver.execute_script ("window.scrollBy(0, 700);")
    # # time.sleep (10)
    #
    # # Locate the Post Description iframe
    # # wait.until (
    # #     EC.presence_of_element_located (
    # #         (By.XPATH, "//iframe[contains(@id,'tiny-react')]")
    # #     )
    # # )
    #
    # iframe = wait.until (
    #     EC.presence_of_element_located (
    #         (By.XPATH, "//iframe[contains(@id,'tiny-react')]")
    #     )
    # )
    #
    # driver.switch_to.frame (iframe)
    #
    # editor = wait.until (
    #     EC.visibility_of_element_located ((By.TAG_NAME, "body"))
    # )
    #
    # editor.click ()
    # editor.send_keys (presence_description)
    #
    # driver.switch_to.default_content ()
    #
    #
    #
    #
    #
    #
    #
    #
    # time.sleep (2)
    #
    # wait.until (
    #     EC.element_to_be_clickable (
    #         (By.XPATH, "//button[@class='cp-v7-btn-pub ant-tooltip-open']")
    #     )
    # ).click ()
    # time.sleep (15)

    # -------------------------
    # Post Creation
    # -------------------------

    announcement = wait.until (
        EC.element_to_be_clickable (
            (By.XPATH, "//button[normalize-space()='Announcement']")
        )
    )

    driver.execute_script ("arguments[0].click();", announcement)

    print ("Announcement clicked")
    time.sleep (2)

    iframe = wait.until (
        EC.presence_of_element_located (
            (By.XPATH, "//iframe[contains(@id,'tiny-react')]")
        )
    )
    print ("Iframe found")

    driver.execute_script (
        "arguments[0].scrollIntoView({block:'center'});",
        iframe
    )
    print ("Scrolled to iframe")

    time.sleep (2)


    driver.switch_to.frame(iframe)
    print ("Switched to iframe")

    editor = wait.until(
        EC.element_to_be_clickable(
            (By.TAG_NAME, "body")
        )
    )
    print ("Editor found")

    editor.click ()
    print ("Editor clicked")
    time.sleep (1)
    editor.send_keys (presence_description)
    print ("Text entered")

    driver.switch_to.default_content ()

    print ("Post Description Entered")
    time.sleep (2)


    publish = wait.until (
        EC.element_to_be_clickable (
            (By.XPATH, "//button[contains(.,'Publish')]")
        )
    )

    driver.execute_script ("arguments[0].click();", publish)
    time.sleep (10)

    #verification

    wait.until (
        EC.element_to_be_clickable (
            (By.XPATH, "//img[@alt='My Presences']")
        )
    ).click ()
    time.sleep (10)

    wait.until (
        EC.element_to_be_clickable (
            (By.XPATH, "//body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/div[2]")
        )
    ).click ()
    time.sleep (10)

    Presence = driver.find_element (By.XPATH, "//span[@class='Post-Title']")
    print (Presence.text)


    wait.until (
        EC.element_to_be_clickable (
            (By.XPATH, "//img[@class='Channel-Image-Container relative ']")
        )
    ).click ()
    time.sleep (10)

    Channel = wait.until (
        EC.visibility_of_element_located(
            (By.XPATH, f"//div[contains(@class,'Text-Neutral-Strong')]//p")
        )
    )

    print ("Channel:", repr(Channel.text))

    Post = wait.until (
        EC.visibility_of_element_located(
            (By.XPATH, "//div[contains(@class,'prose')]//p")
        )
    )

    print ("Post:", Post.text)

    time.sleep (5)

    wait.until (
        EC.element_to_be_clickable (
            (By.XPATH, "//span[normalize-space()='Home']")
        )
    ).click ()
    time.sleep (5)

    assert Presence == presence_heading
    assert Channel == presence_heading
    assert Post == presence_description

    print ("✅ Presence creation verification completed successfully.")




    print("Presence Published Successfully")

except Exception as e:


    print(e)
    # driver.save_screenshot("Part1_Error.png")
    #
    # print ("Heading entered")
    #
    driver.execute_script ("window.scrollBy(0,700);")
    print ("Done")
    #
    # print ("Finding iframe...")
    #
    # iframe = wait.until (...)
    # print ("Iframe found")
    #
    # driver.switch_to.frame (iframe)
    # print ("Inside iframe")
    #
    # editor.send_keys (...)
    # print ("Description entered")
    #
