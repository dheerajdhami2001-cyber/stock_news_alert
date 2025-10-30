
import requests
from twilio.rest import Client


STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"



PARAMETERSTOCKS = {"function" : "TIME_SERIES_DAILY",
    "symbol" : STOCK_NAME,
    "outputsize" : "full",
   "apikey" : "REDACTED_ALPHA_VANTAGE_KEY_ABC123"
                  }

price = requests.get(STOCK_ENDPOINT, params=PARAMETERSTOCKS)
price.raise_for_status()
price_data = price.json()
yesterday = list(price_data["Time Series (Daily)"].keys())[0]
yesterday_price = float(price_data["Time Series (Daily)"][yesterday]["4. close"])
print (yesterday_price)



day_before = list(price_data["Time Series (Daily)"].keys())[1]
day_before_price = float(price_data["Time Series (Daily)"][day_before]["4. close"])
print(day_before_price)

difference = yesterday_price-day_before_price
difference_percent = (difference*100)/day_before_price
print(f"{difference_percent:.2f}%")



parameters = {"q" : COMPANY_NAME,
    "apikey" : "REDACTED_NEWSAPI_KEY_XYZ789",
}

news = requests.get(NEWS_ENDPOINT, params=parameters)
news.raise_for_status()
news_data = news.json()
top_3 = news_data["articles"][0:3]



if difference_percent > 0:
    for article in top_3:
        account_sid = 'ACXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'
        auth_token = 'REDACTED_TWILIO_AUTH_TOKEN_1234567890'
        client = Client(account_sid, auth_token)

        message = client.messages.create(
            from_='whatsapp:+10000000000',
            body = f"TSLA:🔺{difference_percent:.2f}%\n"
                   f"title:{article["title"]}\n"
                   f"Brief: {article['description']}\n"
                   f"URL: {article['url']}",

            to='whatsapp:+919999999999'
        )

        print(message.sid)


if difference_percent < 0:
    for article in top_3:
        account_sid = 'ACXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'
        auth_token = 'REDACTED_TWILIO_AUTH_TOKEN_1234567890'
        client = Client(account_sid, auth_token)

        message = client.messages.create(
            from_="whatsapp:+10000000000",
            body = f"TSLA:🔻{difference_percent:.2f}%\n"
                   f"title:{article["title"]}\n"
                   f"Brief: {article['description']}\n"
                   f"URL: {article['url']}",
            to='whatsapp:+919999999999'
        )

        print(message.sid)