import json
import os
from src.config import CACHE_FILE_PATH
from src.api_client import ApiClient

class DataManager:
    """
    Handles data persistence (caching) and business logic (filtering/sorting).
    """

    def __init__(self):
        self.api_client = ApiClient()
        self.data = {
            "users": [],
            "posts": []
        }

    def load_data(self, force_refresh=False):
        """
        Loads data from local cache if available; otherwise fetches from API.
        
        Args:
            force_refresh (bool): If True, ignores cache and fetches fresh data.
            
        Returns:
            bool: True if data is ready, False if failed.
        """
        if not force_refresh and os.path.exists(CACHE_FILE_PATH):
            try:
                with open(CACHE_FILE_PATH, 'r') as f:
                    self.data = json.load(f)
                return True
            except json.JSONDecodeError:
                print("Cache file is corrupted. Fetching fresh data...")

        # Fetch fresh data
        users = self.api_client.fetch_endpoint("/users")
        posts = self.api_client.fetch_endpoint("/posts")

        if users is not None and posts is not None:
            self.data["users"] = users
            self.data["posts"] = posts
            self._save_to_cache()
            return True
        
        return False

    def _save_to_cache(self):
        """Saves current memory state to JSON file."""
        try:
            with open(CACHE_FILE_PATH, 'w') as f:
                json.dump(self.data, f, indent=4)
        except IOError as e:
            print(f"Error saving cache: {e}")

    def get_user_map(self):
        """Returns a dict mapping UserID -> Username for easy lookup."""
        return {user['id']: user['username'] for user in self.data['users']}

    def filter_posts(self, user_id=None):
        """
        Returns a list of posts, optionally filtered by User ID.
        """
        if user_id:
            # List comprehension for filtering
            return [p for p in self.data['posts'] if p['userId'] == user_id]
        return self.data['posts']

    def get_post_by_id(self, post_id):
        """
        Finds a specific post by its ID.
        """
        for post in self.data['posts']:
            if post['id'] == post_id:
                return post
        return None