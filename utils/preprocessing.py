import pandas as pd

# ---------------- FEATURES ----------------
FEATURE_COLUMNS = [
    "lines_of_code",
    "cyclomatic_complexity",
    "num_functions",
    "num_classes",
    "comment_density",
    "code_churn",
    "developer_experience_years",
    "num_developers",
    "commit_frequency",
    "bug_fix_commits",
    "past_defects",
    "test_coverage",
    "duplication_percentage",
    "avg_function_length",
    "depth_of_inheritance",
    "response_for_class",
    "coupling_between_objects",
    "lack_of_cohesion",
    "build_failures",
    "static_analysis_warnings",
    "security_vulnerabilities",
    "performance_issues"
]


# ---------------- FEATURE ENGINEERING ----------------
def feature_engineering(df):
    df = df.copy()

    df["complexity_per_function"] = df["cyclomatic_complexity"] / (df["num_functions"] + 1)
    df["churn_per_developer"] = df["code_churn"] / (df["num_developers"] + 1)
    df["bugs_per_loc"] = df["past_defects"] / (df["lines_of_code"] + 1)

    return df


# ---------------- PIPELINE ----------------
def preprocess(df):
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()
    df = feature_engineering(df)
    return df