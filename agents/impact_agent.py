def impact_agent(state):

    impacts = []

    for item in state["semantic_results"]:

        similarity = item["similarity"]

        if similarity > 0.95:
            impact = "Low Impact"

        elif similarity > 0.80:
            impact = "Medium Impact"

        else:
            impact = "High Impact"

        impacts.append(
            {
                "impact": impact,
                "similarity": similarity
            }
        )

    state["impact_results"] = impacts

    return state