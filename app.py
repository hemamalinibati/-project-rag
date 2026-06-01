from validator import validate
from sow_generator import generate_sow

deal = {
    "client_name": "Acme Health",
    "industry": "Healthcare",
    "project_type": "Cloud Migration",
    "objectives": [
        "Migrate legacy systems to AWS",
        "Improve scalability",
        "Ensure HIPAA compliance"
    ],
    "timeline": "6 months",
    "budget_range": "$250k-$500k"
}

deal = validate(deal)

result = generate_sow(deal)

print(result)