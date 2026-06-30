from rapidfuzz import fuzz

AI_SKILLS = {
    "python": 10,
    "machine learning": 10,
    "deep learning": 10,
    "llm": 12,
    "fine-tuning llms": 12,
    "rag": 12,
    "langchain": 8,
    "langgraph": 8,
    "nlp": 10,
    "transformers": 10,
    "pytorch": 8,
    "tensorflow": 8,
    "huggingface": 8,
    "vector database": 8,
    "milvus": 8,
    "pinecone": 8,
    "faiss": 8,
    "docker": 5,
    "aws": 5,
    "gcp": 5,
    "azure": 5,
}


def score_skills(candidate):

    score = 0

    for skill in candidate.get("skills", []):

        skill_name = skill.get("name", "").lower()

        for target, weight in AI_SKILLS.items():

            if fuzz.partial_ratio(skill_name, target) >= 85:

                score += weight

                if skill.get("proficiency") == "advanced":
                    score += 3

                elif skill.get("proficiency") == "intermediate":
                    score += 2

                score += min(skill.get("endorsements", 0) / 10, 5)

                score += min(skill.get("duration_months", 0) / 12, 5)

    return min(score, 60)


def score_experience(candidate):

    years = candidate["profile"].get("years_of_experience", 0)

    return min(years * 3, 20)


def score_profile(candidate):

    rr = candidate.get("redrob_signals", {})

    score = 0

    score += rr.get("github_activity_score", 0)

    score += rr.get("profile_completeness_score", 0) / 20

    score += rr.get("interview_completion_rate", 0) * 5

    score += rr.get("offer_acceptance_rate", 0) * 5

    if rr.get("open_to_work_flag"):
        score += 5

    return min(score, 20)


def calculate_score(candidate):

    total = (
        score_skills(candidate)
        + score_experience(candidate)
        + score_profile(candidate)
    )

    return round(total, 2)