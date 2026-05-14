import os
from dotenv import load_dotenv

load_dotenv()

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")
TARGET_EMAIL = EMAIL_USER  # Sending to the same address

SEARCH_CRITERIA = {
    "roles": [
        "Business Analyst",
        "Junior Business Analyst",
        "Associate Business Analyst",
        "Business Systems Analyst"
    ],
    "locations": [
        "Kraków",
        "Warszawa",
        "Remote"
    ],
    "skills": [
        "Business Analysis",
        "Requirements Gathering",
        "SQL",
        "Power BI",
        "BPMN",
        "Process Mapping",
        "Documentation",
        "Stakeholder Communication"
    ]
}
