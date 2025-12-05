import requests
import logging
from src.config import API_BASE_URL, TIMEOUT_SECONDS

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ApiClient:
    """
    Handles all direct network interactions with the API.
    """

    def fetch_endpoint(self, endpoint):
        """
        Fetches data from a specific API endpoint.
        
        Args:
            endpoint (str): The endpoint path (e.g., '/users').
            
        Returns:
            list/dict: The JSON response data.
            None: If the request failed.
        """
        url = f"{API_BASE_URL}{endpoint}"
        try:
            logging.info(f"Fetching data from {url}...")
            response = requests.get(url, timeout=TIMEOUT_SECONDS)
            
            # Raise error for 4xx or 5xx status codes
            response.raise_for_status()
            
            data = response.json()
            
            # Validate basic structure
            if data is None:
                raise ValueError("API returned empty data.")
                
            return data

        except requests.exceptions.Timeout:
            logging.error(f"Request to {url} timed out after {TIMEOUT_SECONDS} seconds.")
        except requests.exceptions.ConnectionError:
            logging.error(f"Network error. Could not connect to {API_BASE_URL}.")
        except requests.exceptions.HTTPError as http_err:
            logging.error(f"HTTP error occurred: {http_err} (Status Code: {response.status_code})")
        except ValueError as ve:
            logging.error(f"Data validation error: {ve}")
        except Exception as err:
            logging.error(f"An unexpected error occurred: {err}")
            
        return None