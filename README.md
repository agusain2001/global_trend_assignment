# Global Trend API Integration Assignment

This project is a modular Python CLI application built for the Global Trend API Integration Internship assignment. It fetches, caches, filters, and displays data from the public JSONPlaceholder API. The design follows clean software architecture by separating API operations, data processing, and user interaction across dedicated modules.

---

## Features

* **Multi-endpoint integration** using `/users` and `/posts`.
* **Local caching** in `data/cache.json` to reduce repeated network calls.
* **Filtering capabilities** to view posts by a specific User ID.
* **Detailed views** for reading the full body of any post.
* **Error handling** for timeouts, network issues, and malformed responses.
* **Unit tests** validating filtering logic and data management.

---

## Directory Structure

```
global_trend_assignment/
├── src/
│   ├── api_client.py       # Manages GET requests to the API
│   ├── data_manager.py     # Handles caching and business logic
│   ├── cli.py              # CLI interaction and user commands
│   └── config.py           # Configuration and constants
├── tests/                  # Unit test suite
├── data/                   # Automatically created for cache files
└── main.py                 # Application entry point
```

---

## Setup Instructions

### 1. Prerequisites

* Python 3.8 or higher
* pip package installer

### 2. Installation

Install dependencies after cloning the project:

```
pip install -r requirements.txt
```

### 3. Running the Application

Start the interactive CLI:

```
python main.py
```

### 4. Running Tests

Run the unit test suite:

```
python -m unittest tests/test_app.py
```

---

## Usage Guide

### View All Posts

Shows a paginated list of posts along with author names.

### Filter Posts by User

Enter a User ID, for example:

```
1
```

This displays posts created by that user.

### View Post Details

Enter a Post ID, for example:

```
1
```

This shows the full body text of that post.

### Refresh Cache

Fetches new data from the API and updates the local cache file.

---

## Assumptions

* The JSONPlaceholder API is reachable.
* API maintains consistent mapping of user and post data.
* Local storage is available to write cache files.

---

## License

This project is for educational and assessment use as part of the internship assignment.
