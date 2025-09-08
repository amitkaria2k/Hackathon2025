# AI Documentation Assistant Configuration

"""
Configuration settings for the AI Documentation Assistant
"""

import os

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Configuration
API_HOST = "0.0.0.0"
API_PORT = 8000
API_TITLE = "AI Documentation Assistant"
API_VERSION = "1.0.0"

# Database Configuration
DATABASE_URL = "sqlite:///data/ai_docs.db"
WORKFLOW_DATABASE_URL = "sqlite:///data/workflows.db"

# Template Configuration
TEMPLATE_DIR = "templates"
EXPORT_DIR = "exports"

# AI Configuration - Azure OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv(
    "AZURE_OPENAI_ENDPOINT", "https://oai.azure.com/portal"
)
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")
AZURE_OPENAI_DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4")
LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY")

# Process Libraries supported
PROCESS_LIBRARIES = [
    "ISO 9001",
    "PMBOK",
    "PRINCE2",
    "Agile",
    "Waterfall",
    "ITIL",
    "COBIT",
    "Six Sigma",
    "Lean",
    "Custom",
]

# Document Types that can be generated
DOCUMENT_TYPES = [
    "Project Management Plan (PMP)",
    "Project Charter",
    "Time Management Plan",
    "Configuration Management Plan",
    "Communication Plan",
    "Risk Management Plan",
    "Quality Management Plan",
    "Technical Specifications",
    "Requirements Document",
    "Test Plan",
    "Deployment Plan",
]

# Workflow Configuration
APPROVAL_STAGES = {
    "project_management_plan": [
        {"stage": "technical_review", "approvers": ["tech_lead", "architect"]},
        {
            "stage": "management_review",
            "approvers": ["project_manager", "department_head"],
        },
        {
            "stage": "stakeholder_approval",
            "approvers": ["client_representative", "sponsor"],
        },
    ],
    "project_charter": [
        {"stage": "management_review", "approvers": ["project_manager"]},
        {"stage": "executive_approval", "approvers": ["sponsor", "executive_director"]},
    ],
    "time_management_plan": [
        {"stage": "technical_review", "approvers": ["tech_lead"]},
        {"stage": "management_approval", "approvers": ["project_manager"]},
    ],
    "configuration_management_plan": [
        {"stage": "technical_review", "approvers": ["tech_lead", "qa_lead"]},
        {"stage": "management_approval", "approvers": ["project_manager"]},
    ],
    "communication_plan": [
        {"stage": "management_review", "approvers": ["project_manager"]},
        {"stage": "stakeholder_approval", "approvers": ["client_representative"]},
    ],
    "risk_management_plan": [
        {"stage": "technical_review", "approvers": ["risk_manager"]},
        {
            "stage": "management_approval",
            "approvers": ["project_manager", "department_head"],
        },
    ],
    "technical_specifications": [
        {
            "stage": "technical_review",
            "approvers": ["tech_lead", "architect", "qa_lead"],
        },
        {"stage": "client_review", "approvers": ["client_technical_lead"]},
        {"stage": "final_approval", "approvers": ["project_manager"]},
    ],
}

# Export Format Configuration
EXPORT_FORMATS = {
    "pdf": {"mime_type": "application/pdf", "extension": ".pdf"},
    "docx": {
        "mime_type": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "extension": ".docx",
    },
    "markdown": {"mime_type": "text/markdown", "extension": ".md"},
}

# Email Configuration (for notifications)
SMTP_SERVER = os.getenv("SMTP_SERVER", "localhost")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USERNAME = os.getenv("SMTP_USERNAME", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
FROM_EMAIL = os.getenv("FROM_EMAIL", "noreply@aidocs.com")

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Security Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-here")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
