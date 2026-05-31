def get_step_metadata(step_name: str) -> dict:
    """Return metadata structure for a learning step in the dashboard."""
    templates = {
        "overview": {
            "title": "Project Overview",
            "what": "Review the goals, dataset and the learning journey.",
            "why": "A strong Data Science project starts با understanding the business goal.",
            "input": "Project brief and dataset information.",
            "process": "Outline the workflow and deliverables.",
            "output": "Clear plan for the data science journey.",
            "insight": "This helps stakeholders understand the problem before any code is written.",
            "next": "Move to data ingestion and see how raw data enters the pipeline.",
        },
    }
    return templates.get(step_name, {})
