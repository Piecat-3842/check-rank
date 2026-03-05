from google_play_scraper import collection
import pandas as pd

def get_top_games(country='us', lang='en'):
    """
    Fetches the top free games from the Google Play Store for a given country and language
    using the google-play-scraper library's collection function.

    Args:
        country (str): The two-letter country code (e.g., 'us', 'vn').
        lang (str): The two-letter language code (e.g., 'en', 'vi').

    Returns:
        pd.DataFrame: A DataFrame containing the rank, title, and developer of the top games.
                       Returns an empty DataFrame if the request fails.
    """
    try:
        # Fetch the top free games collection
        result = collection(
            collection='TOP_FREE',
            category='GAME',
            country=country,
            lang=lang,
            results=50 # Fetch 50 results
        )
        
        # Check if we got any results
        if not result:
            print("Could not fetch top games. The API might have changed or there are no results.")
            return pd.DataFrame()

        games = []
        # The result is a list of apps, let's just rank them as they appear
        for index, app_info in enumerate(result):
            rank = index + 1
            title = app_info.get('title', 'N/A')
            developer = app_info.get('developer', 'N/A')
            app_id = app_info.get('appId', '')
            url = f"https://play.google.com/store/apps/details?id={app_id}" if app_id else "N/A"
            games.append({'Rank': rank, 'Title': title, 'Developer': developer, 'URL': url})

        return pd.DataFrame(games)

    except Exception as e:
        print(f"An error occurred: {e}")
        return pd.DataFrame()

if __name__ == "__main__":
    country_code = input("Enter country code (e.g., us, vn): ")
    lang_code = input("Enter language code (e.g., en, vi): ")
    
    top_games_df = get_top_games(country=country_code, lang=lang_code)
    
    if not top_games_df.empty:
        print(f"\\nTop Free Games in {country_code.upper()}\\n")
        print(top_games_df.to_string()) # Removed index=False to see the full table better in terminal
        
        # Save to CSV
        try:
            top_games_df.to_csv('top_games.csv', index=False, encoding='utf-8')
            print("\\nSuccessfully saved to top_games.csv")
        except IOError as e:
            print(f"\\nError saving to CSV: {e}")

