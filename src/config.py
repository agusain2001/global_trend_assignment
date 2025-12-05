import os

# API Configuration
API_BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT_SECONDS = 5

# File Storage Configuration
DATA_DIR = "data"
CACHE_FILE_NAME = "cache.json"
CACHE_FILE_PATH = os.path.join(DATA_DIR, CACHE_FILE_NAME)

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)