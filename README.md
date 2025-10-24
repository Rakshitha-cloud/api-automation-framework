**API AUTOMATION FRAMEWORK**

Automated API testing framework using Python, Requests, and Pytest. Includes a dummy Flask server for local testing.

**FEATURES**

- Python API client for making GET and POST requests
- Automated tests using Pytest
- Local dummy server using Flask
- Easy to extend with new API endpoints and tests

**PROJECT STRUCTURE**

api-automation-framework/
├── src/
│   └── api_client.py
├── tests/
│   ├── test_health.py
│   └── test_create_item.py
├── dummy_server.py
├── venv/
├── .gitignore
├── requirements.txt
└── README.md

**SETUP & RUN**

1. Clone the repo:

git clone https://github.com/<your-username>/api-automation-framework.git
cd api-automation-framework

2. Create and activate a virtual environment:

python -m venv venv
venv\Scripts\activate

3. Install dependencies:

pip install -r requirements.txt

4. Run the dummy server:

python dummy_server.py

**RUNNING TEST IN NEW TERMINAL:**

pytest -v tests/

**CONTRUBUTING:**

1. Fork the repo
2. Create a branch: git checkout -b feature/your-feature
3. Make changes
4. Commit: git commit -m "Add new feature"
5. Push: git push origin feature/your-feature
6. Open a Pull Request

**LICENSE:**

MIT License
