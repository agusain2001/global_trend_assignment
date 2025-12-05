#!/usr/bin/env python3
from src.cli import CLI

def main():
    """
    Application entry point.
    Initializes and starts the CLI.
    """
    try:
        app = CLI()
        app.start()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user. Exiting...")
    except Exception as e:
        print(f"An unexpected crash occurred: {e}")

if __name__ == "__main__":
    main()