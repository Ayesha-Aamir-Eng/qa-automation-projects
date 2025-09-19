# QA Automation Projects (sample)

This repository contains small, focused QA artifacts you can use to demonstrate basic manual and automation testing skills.

## Contents
- `tests/test_login_saucedemo.py` - Selenium + Pytest tests (valid & invalid login) against https://www.saucedemo.com/
- `postman_collection.json` - Postman v2.1 collection with a GET and a POST request (jsonplaceholder.typicode.com)
- `requirements.txt` - Python packages required to run the Selenium tests
- `pytest.ini` - Pytest configuration

## How to run (Selenium + Pytest)
1. Create a Python virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS / Linux
   venv\Scripts\activate    # Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run tests:
   ```bash
   pytest
   ```
Notes:
- These tests use `webdriver-manager` to download a compatible ChromeDriver at runtime.
- Make sure Chrome is installed on your machine.
- If tests fail intermittently, increase `time.sleep()` or add explicit waits.

## How to use Postman collection
1. Open Postman and import `postman_collection.json`.
2. Run the two requests:
   - `GET Post 1` → expect status 200 and JSON body with a `userId`.
   - `POST Create Post` → expect status 201 and JSON response with `id`.

## What to include in your application
- Add this repo link in your portfolio/GitHub section so hiring managers can see working test scripts.
- Keep README short and clear: show what you automated and how to run it.

---

*Created for quick demonstration of entry-level QA automation tasks.*
