import re


def extract_requirements(jd: str):

    skills = []

    possible_skills = [
        "python",
        "java",
        "react",
        "node",
        "sql",
        "django",
        "flask",
        "ai",
        "ml"
    ]

    for skill in possible_skills:
        if skill.lower() in jd.lower():
            skills.append(skill)

    exp_match = re.search(
        r'(\d+)\+?\s*(years|yrs)',
        jd.lower()
    )

    experience = int(exp_match.group(1)) if exp_match else 0

    return {
        "must_have_skills": skills,
        "experience": experience
    }

def rank_candidates(
    results,
    requirements,
    top_k=10
):

    ranked = []

    required_skills = requirements[
        "must_have_skills"
    ]

    for doc, distance in results:

        content = (
            doc.page_content.lower()
        )

        # SEMANTIC SCORE

        semantic_score = max(
            0,
            100 - (distance * 18)
        )

        matched_skills = []


        # STRICT SKILL MATCHING

        for skill in required_skills:

            if skill.lower() in content:

                matched_skills.append(skill)

        # REMOVE IRRELEVANT CANDIDATES

        # SOFT FILTERING

        skill_match_ratio = 0

        if required_skills:

            skill_match_ratio = (
                len(matched_skills)
                / len(required_skills)
            )

            # COMPLETELY IRRELEVANT
            # VERY LOW SCORE
            if skill_match_ratio == 0:

                semantic_score *= 0.4

        # SKILL MATCH PERCENTAGE
        if not required_skills:
            skill_match_ratio = 0.5

        skill_score = (
            skill_match_ratio * 100
        )


        # FINAL SCORE

        final_score = (
            (semantic_score * 0.6)
            +
            (skill_score * 0.4)
        )


        # EXPERIENCE BONUS
        experience_required = requirements.get(
            "experience",
            0
        )

        candidate_exp = doc.metadata.get(
            "experience_years",
            0
        )

        if candidate_exp >= experience_required:

            final_score += 5


        # CAP SCORE
        final_score = round(
            min(final_score, 99.5),
            2
        )


        # RECOMMENDATION
        if final_score >= 85:

            recommendation = "STRONG HIRE"

        elif final_score >= 70:

            recommendation = "HIRE"

        elif final_score >= 55:

            recommendation = "BORDERLINE"

        else:

            recommendation = "NO HIRE"


        # SUGGESTIONS
        missing_skills = []

        for skill in required_skills:

            if skill not in matched_skills:

                missing_skills.append(skill)

        suggestions = []

        if missing_skills:

            suggestions.append(
                "Improve skills in: "
                + ", ".join(missing_skills)
            )

        # REMOVE VERY LOW QUALITY CANDIDATES

        if final_score < 55:
            continue

        # BUILD RESULT
        ranked.append({

            "name": doc.metadata.get(
                "name",
                "Unknown"
            ),

            "score": final_score,

            "skills": matched_skills,

            "source": doc.metadata.get(
                "source"
            ),

            "recommendation":
                recommendation,

            "suggestions":
                suggestions,

            "semantic_score":
                round(semantic_score, 2),

            "reasoning":
                (
                    f"Strong alignment in "
                    f"{', '.join(matched_skills)} "
                    f"with semantic relevance "
                    f"score {round(semantic_score,2)}"
                )
        })


    # REMOVE DUPLICATES
    unique_ranked = []

    seen = set()

    for c in ranked:

        if c["name"] not in seen:

            unique_ranked.append(c)

            seen.add(c["name"])

    ranked = sorted(
        unique_ranked,
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked[:top_k]


def compare_candidates(candidates):

    report = "\n# CANDIDATE COMPARISON\n\n"

    for idx, c in enumerate(
        candidates,
        start=1
    ):

        report += (
            f"## {idx}. {c['name']}\n"
            f"- Score: {c['score']}\n"
            f"- Skills: "
            f"{', '.join(c['skills'])}\n"
            f"- Recommendation: "
            f"{c['recommendation']}\n"
            f"- Reasoning: "
            f"{c['reasoning']}\n\n"
        )

    return report


def explain_ranking(candidate1, candidate2):

    if candidate1["score"] > candidate2["score"]:

        return (
            f"{candidate1['name']} ranked "
            f"higher than {candidate2['name']} "
            f"because of stronger skill matching "
            f"and higher semantic similarity."
        )

    return (
        f"{candidate2['name']} ranked "
        f"higher than {candidate1['name']} "
        f"because of stronger skill matching "
        f"and higher semantic similarity."
    )


def generate_interview_questions(candidate):

    skills = candidate.get("skills", [])

    questions = []

    for skill in skills:

        questions.append(
            f"Explain your experience "
            f"with {skill}."
        )

    questions.append(
        "Describe a challenging project "
        "you worked on."
    )

    questions.append(
        "How do you optimize performance "
        "in production systems?"
    )

    return questions