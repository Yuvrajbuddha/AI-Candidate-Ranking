def generate_reasoning(candidate):
    """
    Generate a short explanation for why the candidate ranked highly.
    """

    profile = candidate.get("profile", {})
    skills = candidate.get("skills", [])
    signals = candidate.get("redrob_signals", {})

    top_skills = []

    for skill in skills[:5]:
        if "name" in skill:
            top_skills.append(skill["name"])

    skill_text = ", ".join(top_skills)

    years = profile.get("years_of_experience", 0)

    github = signals.get("github_activity_score", 0)

    return (
        f"{years:.1f} years experience. "
        f"Strong skills: {skill_text}. "
        f"GitHub activity score {github}."
    )