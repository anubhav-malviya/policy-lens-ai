def summary_agent(state):

    total = len(state["impact_results"])

    high = sum(
        1
        for x in state["impact_results"]
        if x["impact"] == "High Impact"
    )

    medium = sum(
        1
        for x in state["impact_results"]
        if x["impact"] == "Medium Impact"
    )

    low = sum(
        1
        for x in state["impact_results"]
        if x["impact"] == "Low Impact"
    )

    state["executive_summary"] = f"""
    Total Sections Compared: {total}

    High Impact Changes: {high}

    Medium Impact Changes: {medium}

    Low Impact Changes: {low}
    """

    return state