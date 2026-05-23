import pandas as pd
import urllib.parse
import time
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ─────────────────────────────────────────────
# SEND WHATSAPP MESSAGE
# ─────────────────────────────────────────────
def send_whatsapp(phone, message):

    options = Options()

    # Reuse login session
    options.add_argument(
        "--user-data-dir=C:/whatsapp_session"
    )

    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    try:

        encoded_msg = urllib.parse.quote(message)

        url = (
            f"https://web.whatsapp.com/send"
            f"?phone={phone}"
            f"&text={encoded_msg}"
        )

        print(f"🌐 Opening chat → {phone}")

        driver.get(url)

        wait = WebDriverWait(driver, 60)

        # Wait for WhatsApp to load
        wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    '//div[@contenteditable="true"]'
                )
            )
        )

        time.sleep(5)

        print("✉️ Message loaded")

        # Send button
        send_btn = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    '//button[@aria-label="Send"]'
                )
            )
        )

        send_btn.click()

        time.sleep(5)

        print(f"✅ Message sent to {phone}")

    except Exception as e:

        print(f"❌ Failed for {phone}")
        print(e)

        # Keep browser open briefly to inspect
        time.sleep(10)

    finally:
        driver.quit()


# ─────────────────────────────────────────────
# READ EXCEL
# ─────────────────────────────────────────────
try:

    df = pd.read_excel(
        "birthday.xlsx",
        dtype={"Phone": str}
    )

except Exception as e:

    print("\n❌ Could not open birthday.xlsx")
    print(e)
    exit()


# Clean headers
df.columns = df.columns.str.strip()

print("\nDetected Columns:")
print(df.columns.tolist())


required = [
    "Name",
    "Birth Day",
    "Phone",
    "Custom Message"
]

missing = [
    c for c in required
    if c not in df.columns
]

if missing:

    print("\n❌ Missing columns:")
    print(missing)

    exit()


# ─────────────────────────────────────────────
# CHECK BIRTHDAYS
# ─────────────────────────────────────────────
today = datetime.now()

print(
    f"\n🎂 Birthday check for:"
    f" {today.strftime('%d %B %Y')}\n"
)


for _, row in df.iterrows():

    try:

        name = str(
            row["Name"]
        ).strip()

        # Clean phone
        phone = (
            str(row["Phone"])
            .replace(".0", "")
            .replace(" ", "")
            .replace("+", "")
            .strip()
        )

        # Fix scientific notation
        if "E+" in phone.upper():

            phone = str(
                int(float(phone))
            )

        # Add India code if missing
        if len(phone) == 10:
            phone = "91" + phone

        message = str(
            row["Custom Message"]
        ).strip()

        bday = pd.to_datetime(
            row["Birth Day"],
            errors="coerce"
        )

        if pd.isna(bday):

            print(
                f"⚠️ Skipping {name}"
                " — invalid date"
            )

            continue

    except Exception as e:

        print("⚠️ Error processing row")
        print(e)

        continue

    # Birthday check
    if (
        bday.day == today.day
        and
        bday.month == today.month
    ):

        final_message = (
            f"🎂 Happy Birthday {name}! 🎉\n\n"
            f"{message}\n\n"
            f"Have a wonderful day! 🥳"
        )

        print(
            f"🎁 It's {name}'s birthday!"
        )

        send_whatsapp(
            phone,
            final_message
        )

    else:

        print(
            f"⏭️ Skipping {name}"
            " — not today"
        )


print("\n✅ Done!")