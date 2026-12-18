import os
import requests
import requests_cache as rc
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib

# Initialize the network caching layer globally
rc.install_cache('stock_news_cache', expire_after=3600)


class StockTracker:
    """Manages connections to Alpha Vantage and calculates price vectors."""
    def __init__(self, symbol: str, api_key: str):
        self.symbol = symbol
        self.api_key = api_key
        self.endpoint = "https://www.alphavantage.co/query"

    def get_price_metrics(self) -> tuple:
        """Fetches daily tracking matrices and calculates percentage swings.
        
        Returns:
            tuple: (percentage_change, latest_date, previous_date)
        """
        parameters = {
            "function": "TIME_SERIES_DAILY",
            "symbol": self.symbol,
            "apikey": self.api_key,
            "outputsize": "compact"
        }
        response = requests.get(self.endpoint, params=parameters)
        response.raise_for_status()
        data = response.json()
        
        daily_data = data["Time Series (Daily)"]
        all_dates = list(daily_data.keys())
        
        latest_close = float(daily_data[all_dates[0]]["4. close"])
        previous_close = float(daily_data[all_dates[1]]["4. close"])
        
        difference = latest_close - previous_close
        percentage_change = round((difference / previous_close) * 100, 2)
        
        return percentage_change, all_dates[0], all_dates[1]


class NewsFetcher:
    """Manages structural interactions with the NewsAPI portal."""
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.endpoint = "https://newsapi.org/v2/everything"

    def fetch_top_article(self, symbol: str, start_date: str, end_date: str) -> dict:
        """Queries database for the highest popularity media node within a time frame."""
        parameters = {
            "apiKey": self.api_key,
            "q": f"{symbol} stock news",
            "from": start_date,
            "to": end_date,
            "sortBy": "relevancy",
            "language": "en",
        }
        response = requests.get(self.endpoint, params=parameters)
        response.raise_for_status()
        news_data = response.json()
        
        # Returns the first matching article node dictionary
        return news_data["articles"][0]


class EmailNotifier:
    """Encapsulates MIME layout generation and secure SMTP transfer loops."""
    def __init__(self, sender: str, app_password: str, recipient: str):
        self.sender = sender
        self.password = app_password
        self.recipient = recipient
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 465

    def send_stock_alert(self, symbol: str, change: float, article: dict):
        """Compiles an automated MIME string and safely transfers it to the mail grid."""
        msg = MIMEMultipart()
        msg["From"] = self.sender
        msg["To"] = self.recipient
        msg["Subject"] = f"📈 Alert: {symbol} Price Movement Triggered!"

        # Extract values directly inside the calling boundary safely
        direction_icon = '🔺' if change > 0 else '🔻'
        headline = article.get("title", "No Headline Available")
        summary = article.get("description", "No Summary Provided")
        author = article.get("author", "Unknown Author")
        source = article.get("source", {}).get("name", "Unknown Source")

        body = f"""
        {symbol}: {direction_icon} {abs(change)}%
        
        Headline: {headline}
        Brief: {summary}
        
        By: {author} via {source}
        """
        
        # Render the text configuration inside a UTF-8 secure layout block
        msg.attach(MIMEText(body, "plain", "utf-8"))

        try:
            with smtplib.SMTP_SSL(self.smtp_server, self.smtp_port) as server:
                server.login(self.sender, self.password)
                server.sendmail(self.sender, self.recipient, msg.as_string())
            print(f"✅ Alert dispatch complete! Email sent to {self.recipient}")
        except Exception as e:
            print(f"❌ SMTP Error encountered during notification dispatch: {e}")


# --- CENTRAL PROGRAM EXECUTION LOGIC (THE MAIN CONTROLLER LAYER) ---
if __name__ == "__main__":
    # 1. Structural Global Constants
    TARGET_STOCK = "TSLA"
    COMPANY_NAME = "Tesla"
    ALPHA_VANTAGE_KEY = os.environ["ALPHA_VANTAGE_API_KEY"]
    NEWS_API_TOKEN = os.environ["NEWS_API_KEY"]
    GMAIL_APP_PASS = os.environ["SMTP_APP_PASSWORD"]
    SENDER_ACCOUNT = os.environ["SMTP_EMAIL"]
    RECEIVER_ACCOUNT = os.environ["SMTP_RECIPIENT"]

    # 2. Instantiate OOP System Architecture Classes
    tracker = StockTracker(symbol=TARGET_STOCK, api_key=ALPHA_VANTAGE_KEY)
    news_engine = NewsFetcher(api_key=NEWS_API_TOKEN)
    notifier = EmailNotifier(sender=SENDER_ACCOUNT, app_password=GMAIL_APP_PASS, recipient=RECEIVER_ACCOUNT)

    print("Checking daily stock configurations...")
    try:
        # Calculate market delta metrics
        percentage_change, latest_day, matching_day = tracker.get_price_metrics()
        print(f"Current analysis shows {COMPANY_NAME} ({TARGET_STOCK}) moved {percentage_change}% between {matching_day} and {latest_day}.")

        # 3. Decision Boundary: Evaluate if price change meets threshold metric (5%)
        if abs(percentage_change) >= 1:
            print(f"🚨 Delta change threshold breached! Querying NewsAPI database logs...")
            top_article = news_engine.fetch_top_article(symbol=COMPANY_NAME, start_date=matching_day, end_date=latest_day)
            print(f"Top article found for {COMPANY_NAME}: {top_article.get('title', 'No Title Available')}")
            print("Dispatching secure notification summary container...")
            notifier.send_stock_alert(symbol=COMPANY_NAME, change=percentage_change, article=top_article)
        else:
            print("Stock variance remains within stable parameter thresholds. No alerts dispatched.")
            
    except KeyError as ke:
        print(f"Data Fetching Warning: The market might be currently closed (Weekend/Holiday Layout). Details: Missing Key {ke}")
    except Exception as general_error:
        print(f"System execution loop halted: {general_error}")