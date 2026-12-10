
def allocate_budget(platforms, budget):
    """
    Adjust platform budgets proportionally so their total
    exactly matches the campaign budget.
    """

    budget = int(budget)

    total_budget = sum(
        platform["budget"] for platform in platforms
    )

    if total_budget <= 0:
        raise ValueError(
            "AI returned an invalid budget allocation."
        )

    if total_budget == budget:
        return platforms

    exact_allocations = [
        platform["budget"] * budget / total_budget
        for platform in platforms
    ]

    allocations = [
        int(value) for value in exact_allocations
    ]

    difference = budget - sum(allocations)

    remainder_order = sorted(
        range(len(exact_allocations)),
        key=lambda i: exact_allocations[i] - allocations[i],
        reverse=True
    )

    for i in range(difference):
        allocations[remainder_order[i]] += 1

    for platform, allocation in zip(platforms, allocations):
        platform["budget"] = allocation

    return platforms
