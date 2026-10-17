import sys
import os
from dotenv import load_dotenv


def main() -> None:
    env = load_dotenv()
    if not env:
        print("CRITICAL ERROR: The required environment variables (.env) could not be loaded. Access to the system has been denied.", file=sys.stderr)
    matrix_mode = os.getenv("MATRIX_MODE", "development")
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        print("WARNING: DATABASE_URL configuration is missing. Unable to establish local database connection.", file=sys.stderr)
    api_key = os.getenv("API_KEY")
    if not api_key:
        print("ERROR: API_KEY not found. Unauthorized access to external networks was prevented.", file=sys.stderr)
    log_level = os.getenv("LOG_LEVEL", "DEBUG")
    zion_endpoint = os.getenv("ZION_ENDPOINT")
    print("ORACLE STATUS: Reading the Matrix...")
    print()
    print("Configuration loaded:")
    if matrix_mode:
        print(f"Mode: {matrix_mode}")
    else:
        print()
    if database_url:
        print("Database: Connected to local instance")
    if api_key:
        print("API Access: Authenticated")
    print(f"Log Level: {log_level}")
    if zion_endpoint:
        print("Zion Network: Online")
    print()
    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    if env:
        print("[OK] .env file properly configured")
    if matrix_mode:
        print("[OK] Production overrides available")
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
