import requests
import json

class DeadlockAPI:
    def __init__(self):
        self.scalar_url = "https://api.deadlock-api.com"
        self.assets_url = "https://assets.deadlock-api.com"
    
    def get_match_history(self, account_id):
        try:
            response = requests.get(
                f"{self.scalar_url}/v1/players/{account_id}/match-history"
            )
            if response.ok:
                return response.json()
            else:
                print(f"API Error: {response.status_code}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            return None
    
    def get_hero_name(self, hero_id):
        try: 
            response = requests.get(
                f"{self.assets_url}/v2/heroes/{hero_id}"
            )
            if response.ok:
                return response.json()
            else:
                print(f"Hero API Error: {response.status_code}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            return None
    
    def get_steam_username(self, account_id, username):
        try: 
            response = requests.get(
                f"{self.scalar_url}/v1/players/steam-search",
                params={"search_query": username}  # Changed to search_query
            )
            if response.ok:
                result = response.json()
                
                # If it's a list, find the matching account_id
                if isinstance(result, list):
                    for player in result:
                        if player.get("account_id") == int(account_id):
                            print(f"✓ Found exact match: {player['personaname']}")
                            return player["personaname"]
                    
                    # If no exact match, return first result
                    if len(result) > 0:
                        print(f"Using first result: {result[0]['personaname']}")
                        return result[0]["personaname"]
                
                # If it's a single object
                elif isinstance(result, dict):
                    return result.get("personaname")
                
                return result
            else:
                print(f"Player API Error: {response.status_code}")
                print(f"Response text: {response.text}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            return None