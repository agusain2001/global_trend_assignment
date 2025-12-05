import unittest
from unittest.mock import MagicMock, patch
from src.data_manager import DataManager

class TestGlobalTrendApp(unittest.TestCase):
    
    def setUp(self):
        """Set up a fresh DataManager with mock data before each test."""
        self.manager = DataManager()
        # Inject mock data directly into the manager to avoid API calls during tests
        self.manager.data = {
            "users": [
                {"id": 1, "username": "Alice"},
                {"id": 2, "username": "Bob"}
            ],
            "posts": [
                {"userId": 1, "id": 101, "title": "Alice Post 1", "body": "Content"},
                {"userId": 1, "id": 102, "title": "Alice Post 2", "body": "Content"},
                {"userId": 2, "id": 201, "title": "Bob Post 1", "body": "Content"}
            ]
        }

    def test_filter_posts_by_user(self):
        """Test that filtering by User ID works correctly."""
        alice_posts = self.manager.filter_posts(user_id=1)
        self.assertEqual(len(alice_posts), 2)
        self.assertEqual(alice_posts[0]['id'], 101)

        bob_posts = self.manager.filter_posts(user_id=2)
        self.assertEqual(len(bob_posts), 1)

        empty_posts = self.manager.filter_posts(user_id=99)
        self.assertEqual(len(empty_posts), 0)

    def test_get_post_by_id(self):
        """Test retrieving a single post details."""
        post = self.manager.get_post_by_id(101)
        self.assertIsNotNone(post)
        self.assertEqual(post['title'], "Alice Post 1")

        missing_post = self.manager.get_post_by_id(999)
        self.assertIsNone(missing_post)

    def test_user_map_generation(self):
        """Test that the user map is created correctly."""
        user_map = self.manager.get_user_map()
        self.assertEqual(user_map[1], "Alice")
        self.assertEqual(user_map[2], "Bob")

if __name__ == '__main__':
    unittest.main()