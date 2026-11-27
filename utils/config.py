
import os
import json
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

# Sensitive data
STANDARD_USERNAME = os.getenv("STANDARD_USERNAME")
VISUAL_USERNAME = os.getenv("VISUAL_USERNAME")
SAUCE_PASSWORD = os.getenv("SAUCE_PASSWORD")


# Non-sensitive test data
with open(BASE_DIR / "test-datafiles" / "test_logindata.json") as file:
    INVALID_LOGIN_DATA = json.load(file)


