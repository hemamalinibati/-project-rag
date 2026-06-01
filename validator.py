def validate(data):

    if "client_name" not in data:
        data["client_name"] = "Unknown"

    if "timeline" not in data:
        data["timeline"] = "TBD"

    if "budget_range" not in data:
        data["budget_range"] = "Not Specified"

    return data