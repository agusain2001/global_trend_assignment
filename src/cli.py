import sys
from src.data_manager import DataManager

class CLI:
    """
    Command Line Interface handler.
    Separates UI logic from business logic.
    """
    
    def __init__(self):
        self.manager = DataManager()

    def start(self):
        print("=== GLOBAL TREND API ASSIGNMENT ===")
        print("Initializing Application...")
        
        if not self.manager.load_data():
            print("CRITICAL ERROR: Failed to load data from API or Cache.")
            print("Please check your internet connection and try again.")
            return

        self.user_map = self.manager.get_user_map()
        self._main_loop()

    def _main_loop(self):
        while True:
            print("\n" + "="*30)
            print(" MAIN MENU ")
            print("="*30)
            print("1. View All Posts")
            print("2. Filter Posts by User ID")
            print("3. View Post Details (by Post ID)")
            print("4. Force Refresh Data (API Call)")
            print("5. Exit")
            
            choice = input("\nEnter choice (1-5): ").strip()

            if choice == '1':
                self._show_post_list()
            elif choice == '2':
                self._filter_by_user()
            elif choice == '3':
                self._show_post_details()
            elif choice == '4':
                print("Refreshing data...")
                if self.manager.load_data(force_refresh=True):
                    print("Data refreshed successfully.")
                    self.user_map = self.manager.get_user_map()
                else:
                    print("Failed to refresh data.")
            elif choice == '5':
                print("Exiting application. Goodbye!")
                sys.exit()
            else:
                print("Invalid choice. Please try again.")

    def _show_post_list(self, posts=None):
        """Displays a tabular list of posts."""
        if posts is None:
            posts = self.manager.filter_posts()

        print(f"\n{'ID':<5} | {'Author':<15} | {'Title'}")
        print("-" * 60)
        
        limit = 10  # Pagination simulation for readability
        for post in posts[:limit]:
            username = self.user_map.get(post['userId'], 'Unknown')
            # Truncate title if too long
            title = (post['title'][:35] + '..') if len(post['title']) > 35 else post['title']
            print(f"{post['id']:<5} | {username:<15} | {title}")
            
        print(f"\n... Showing {min(limit, len(posts))} of {len(posts)} items.")

    def _filter_by_user(self):
        try:
            user_id = int(input("Enter User ID to filter: "))
            posts = self.manager.filter_posts(user_id)
            
            if not posts:
                print(f"No posts found for User ID {user_id}.")
            else:
                print(f"\nFound {len(posts)} posts for User ID {user_id}:")
                self._show_post_list(posts)
        except ValueError:
            print("Error: Please enter a valid numeric User ID.")

    def _show_post_details(self):
        try:
            post_id = int(input("Enter Post ID to view: "))
            post = self.manager.get_post_by_id(post_id)
            
            if post:
                username = self.user_map.get(post['userId'], 'Unknown')
                print("\n" + "*"*40)
                print(f" POST DETAILS (ID: {post['id']})")
                print("*"*40)
                print(f"Author: {username} (User ID: {post['userId']})")
                print(f"Title:  {post['title']}")
                print("-" * 40)
                print(f"{post['body']}")
                print("*"*40)
            else:
                print("Post not found.")
        except ValueError:
            print("Error: Please enter a valid numeric Post ID.")