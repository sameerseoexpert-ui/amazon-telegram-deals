
import os
import requests

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL_ID = os.environ["CHANNEL_ID"]

def post_deal():
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    message = """
🔥 <b>Amazon Deals India</b>

🎁 Amazing Shopping Offers

🛒 Check today's deals:
https://www.amazon.in/

⚡ Don't miss exciting discounts!

#ad #AmazonDeals

As an Amazon Associate I earn from qualifying purchases.
"""

    response = requests.post(
        url,
        data={
            "chat_id": CHANNEL_ID,
            "text": message,
            "parse_mode": "HTML"
        },
        timeout=30
    )

    response.raise_for_status()
    print("Telegram post successful!")

if __name__ == "__main__":
    post_deal()
