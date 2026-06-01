

def generate_sow(data):

    scope = []
    deliverables = []

    project = data.get("project_type")
    industry = data.get("industry")

    if project in knowledge:
        scope.extend(
            knowledge[project]["scope"]
        )

        deliverables.extend(
            knowledge[project]["deliverables"]
        )

    if industry in knowledge:
        scope.extend(
            knowledge[industry]["scope"]
        )

        deliverables.extend(
            knowledge[industry]["deliverables"]
        )

    return {
        "client": data["client_name"],
        "project_type": project,
        "scope": scope,
        "deliverables": deliverables,
        "timeline": data["timeline"],
        "budget": data["budget_range"]
    }