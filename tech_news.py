from phi.agent import Agent
import requests
import os
import dotenv

dotenv.load_dotenv()  # Load environment variables from .env file
# Set your NewsAPI key
NEWS_API_KEY = os.getenv("NEWS_API_KEY")  # store in environment variable for safety
BASE_URL = "https://newsapi.org/v2/top-headlines"

# Define a function to fetch tech news
def fetch_tech_news():
    params = {
        "category": "technology",
        "language": "en",
        "pageSize": 5,  # get top 5 headlines
        "apiKey": NEWS_API_KEY
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()
    
    print(data)

# Create the Agent
news = Agent(
    name="Tech News",
    description="A news agent that provides the latest updates in technology.",
    instructions="""
    When asked, fetch the latest technology news headlines 
    from trusted sources and return them in a clear, concise list with links.
    """,
    functions=[fetch_tech_news]
)

# Example usage:
if __name__ == "__main__":
    print("Latest Technology News:\n")
    print(fetch_tech_news())
