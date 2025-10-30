# Automated Stock News WhatsApp Notifier

A Python script that monitors the daily performance of a specified stock. If the stock's price increases or decreases by a significant margin, the script fetches the top 3 relevant news articles and sends a formatted WhatsApp message with the stock update and news highlights.

This project is a powerful demonstration of API integration, data processing, and automation, using Alpha Vantage for stock data, NewsAPI for news, and Twilio for sending WhatsApp notifications.

## Key Features

-   **Daily Stock Monitoring:** Automatically fetches the latest end-of-day stock prices from Alpha Vantage.
-   **Price Fluctuation Analysis:** Calculates the percentage difference between the last two closing days.
-   **Relevant News Aggregation:** Pulls the latest top 3 news articles related to the company from NewsAPI.
-   **WhatsApp Alerts:** Sends a concise, well-formatted message via WhatsApp, complete with a 🔺 or 🔻 emoji to indicate the stock's movement.
-   **Secure Credential Management:** Built to work with environment variables to keep your secret API keys and tokens secure.
-   **Cloud-Ready:** Designed for automated daily execution on a cloud service like PythonAnywhere.

## Project Setup & Configuration

This project requires credentials from three different services. Follow these steps carefully.

### 1. Prerequisites

-   Python 3.x
-   An [Alpha Vantage](https://www.alphavantage.co/) account (free tier is sufficient).
-   A [NewsAPI](https://newsapi.org/) account (free developer plan is sufficient).
-   A [Twilio](https://www.twilio.com/) account (free trial is sufficient).
-   `pip` (Python package installer).

### 2. Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/dheerajdhami2001-cyber/stock_news_alert.git
    ```

2.  **Navigate into the project directory:**
    ```bash
    cd stock_news_alert
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install requests twilio
    ```

### 3. Acquiring Your API Credentials

1.  **Alpha Vantage API Key:**
    -   Sign up for a free account on [Alpha Vantage](https://www.alphavantage.co/support/#api-key).
    -   Your API key will be available on your account dashboard.

2.  **NewsAPI API Key:**
    -   Sign up for a free developer account on [NewsAPI](https://newsapi.org/register).
    -   Your API key will be visible on your account dashboard after you log in.

3.  **Twilio Credentials & WhatsApp Sandbox Setup:**
    -   Sign up for a free trial account on [Twilio](https://www.twilio.com/).
    -   From your account console dashboard, note down your **Account SID** and **Auth Token**.
    -   **Crucially, you must set up the Twilio Sandbox for WhatsApp:**
        1.  Navigate to **Messaging > Try it out > Send a WhatsApp message**.
        2.  Follow the instructions on the screen. You will need to send a specific code (e.g., `join wide-lion`) from your phone to the Twilio Sandbox phone number. This connects your phone as a valid recipient.
        3.  Note down the **Twilio Sandbox phone number**.

### 4. Securing Your Credentials with Environment Variables

**Do not hardcode your secret keys in the script.** The professional way is to use environment variables.

**How to Set Environment Variables:**

-   **On macOS/Linux:**
    ```bash
    export ALPHA_VANTAGE_API_KEY="Your_Alpha_Vantage_Key"
    export NEWS_API_KEY="Your_NewsAPI_Key"
    export TWILIO_ACCOUNT_SID="Your_Twilio_Account_SID"
    export TWILIO_AUTH_TOKEN="Your_Twilio_Auth_Token"
    export TWILIO_WHATSAPP_NUMBER="whatsapp:Your_Twilio_Sandbox_Number"
    export RECIPIENT_WHATSAPP_NUMBER="whatsapp:Your_Phone_Number_With_Country_Code"
    ```
-   **On Windows:**
    ```bash
    set ALPHA_VANTAGE_API_KEY="Your_Alpha_Vantage_Key"
    # ... and so on for the other variables
    ```

**Update `main.py` to Use Environment Variables:**
Modify your Python code to securely read these variables.

```python
import os
import requests
from twilio.rest import Client

# Securely fetch credentials
ALPHA_VANTAGE_KEY = os.environ.get("ALPHA_VANTAGE_API_KEY")
NEWS_API_KEY = os.environ.get("NEWS_API_KEY")
TWILIO_SID = os.environ.get("TWILIO_ACCOUNT_SID")
TWILIO_AUTH = os.environ.get("TWILIO_AUTH_TOKEN")
TWILIO_NUMBER = os.environ.get("TWILIO_WHATSAPP_NUMBER")
RECIPIENT_NUMBER = os.environ.get("RECIPIENT_WHATSAPP_NUMBER")

# ... rest of your code ...

# When sending the message, use the variables:
client = Client(TWILIO_SID, TWILIO_AUTH)
message = client.messages.create(
    from_=TWILIO_NUMBER,
    body=formatted_message, # your formatted message string
    to=RECIPIENT_NUMBER
)
```

## Deployment to the Cloud (PythonAnywhere)

To run this script automatically every day, deploy it to a service like PythonAnywhere.

**Recommended Schedule:** Run this script once per day after the stock market closes. A good time is around **10:00 PM UTC** (which is after the US markets close).

**Steps to Deploy:**

1.  **Create a free PythonAnywhere account.**
2.  **Set Environment Variables:**
    -   Go to the "Web" tab and scroll down to the "Environment variables" section.
    -   Add each variable and its value (e.g., `ALPHA_VANTAGE_API_KEY` and `Your_Key`).
3.  **Upload Your Files:**
    -   Go to the "Files" tab and upload your modified `main.py` file.
4.  **Set Up a Scheduled Task:**
    -   Go to the "Tasks" tab.
    -   Create a new "Daily task".
    -   Set the time you want the script to run (e.g., `22:00` UTC).
    -   In the command box, enter: `python3 /home/YourUsername/main.py` (replace `YourUsername` with your PythonAnywhere username).
    -   Click "Create task".

Your script will now run automatically at the end of each trading day, sending you a WhatsApp alert if there's significant news.

## Acknowledgments

This project was inspired by and completed with the guidance of the **[100 Days of Code: The Complete Python Pro Bootcamp](https://www.udemy.com/course/100-days-of-code/)** by Dr. Angela Yu.
