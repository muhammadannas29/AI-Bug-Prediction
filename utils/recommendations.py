def generate_recommendations(data):
    recs = []

    if data["test_coverage"] < 60:
        recs.append("Increase test coverage above 70%")

    if data["code_churn"] > 100:
        recs.append("Reduce code churn and stabilize releases")

    if data["duplication_percentage"] > 20:
        recs.append("Refactor duplicate code")

    if data["cyclomatic_complexity"] > 15:
        recs.append("Reduce complexity by splitting functions")

    return recs