import re

from tools.rag_tools import semantic_search

from tools.matching_tools import (
    extract_requirements,
    rank_candidates,
    compare_candidates,
    generate_interview_questions
)


def parse_jd(state):

    print("\n[Agent] Parsing Input...")

    state["messages"].append(
        "Input Received"
    )

    return state


def extract_req_node(state):

    print(
        "\n[Agent] Extracting Requirements..."
    )

    requirements = extract_requirements(
        state["job_description"]
    )

    print(
        f"\n[Reasoning] Skills Found: "
        f"{requirements['must_have_skills']}"
    )

    state["requirements"] = requirements

    state["messages"].append(
        "Requirements Extracted"
    )

    return state


def search_resumes_node(state):

    print(
        "\n[Agent] Searching Resumes..."
    )

    state["candidates"] = semantic_search(
        state["job_description"]
    )

    print(
        f"\n[Reasoning] Retrieved "
        f"{len(state['candidates'])} "
        f"resume chunks"
    )

    state["messages"].append(
        "Resumes Retrieved"
    )

    return state

def rank_candidates_node(state):

    import re

    print(
        "\n[Agent] Ranking Candidates..."
    )

    # DEFAULT VALUE
    top_k = 10

    # EXTRACT TOP-K FROM QUERY
    match = re.findall(
        r'top\s+(\d+)',
        state["job_description"].lower()
    )

    if match:

        top_k = int(match[-1])

    print(
        f"\n[Reasoning] Selecting "
        f"top {top_k} candidates"
    )

    state["rankings"] = rank_candidates(
        state["candidates"],
        state["requirements"],
        top_k=top_k
    )

    print(
        f"\n[Reasoning] Final shortlisted "
        f"candidates: "
        f"{len(state['rankings'])}"
    )

    state["messages"].append(
        "Candidates Ranked"
    )

    return state







def generate_report_node(state):

    print(
        "\n[Agent] Generating Final Report..."
    )

    if not state["rankings"]:

        state["final_report"] = (
            "# NO MATCHES FOUND\n\n"
            "No suitable candidates found.\n\n"
            "Try:\n"
            "- Broader skills\n"
            "- Lower experience requirement\n"
            "- More resumes"
        )

        return state

    report = "\n# TOP MATCHES\n\n"

    for idx, c in enumerate(
        state["rankings"],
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
            f"{c['reasoning']}\n"
        )

        if c["suggestions"]:

            report += (
                f"- Suggestions: "
                f"{', '.join(c['suggestions'])}\n"
            )

        questions = generate_interview_questions(c)

        report += "\nInterview Questions:\n"

        for q in questions:

            report += f"  • {q}\n"

        report += "\n"

    state["final_report"] = report

    state["messages"].append(
        "Report Generated"
    )

    return state


def run_agent(
    job_description,
    existing_state=None
):

    from agents.graph_builder import (
        build_graph
    )

    graph = build_graph()

    # MEMORY SUPPORT
    if existing_state:

        state = existing_state

        # HANDLE DEEP ANALYSIS
        if "deep analysis" in job_description.lower():

            matches = re.findall(
                r'top\s+(\d+)',
                state["job_description"].lower()
            )

            if matches:

                # TAKE THE MOST RECENT TOP-K
                top_k = int(matches[-1])

            else:

                top_k = 3

            top_candidates = (
                state["rankings"][:top_k]
            )

            report = "\n# DEEP ANALYSIS REPORT\n\n"

            for idx, c in enumerate(
                top_candidates,
                start=1
            ):

                report += (
                    f"## {idx}. {c['name']}\n"
                    f"- Final Score: {c['score']}\n"
                    f"- Recommendation: "
                    f"{c['recommendation']}\n"
                    f"- Strengths: "
                    f"{', '.join(c['skills'])}\n"
                    f"- Semantic Match Score: "
                    f"{c['semantic_score']}\n"
                )

                if c["suggestions"]:

                    report += (
                        f"- Improvement Areas: "
                        f"{', '.join(c['suggestions'])}\n"
                    )

                report += "\n"

            state["final_report"] = report

            return state

        # HANDLE COMPARE QUERY
        if "compare" in job_description.lower():

            matches = re.findall(
                r'top\s+(\d+)',
                job_description.lower()
            )

            if matches:

                compare_k = int(matches[-1])

            else:

                compare_k = 3

            comparison = compare_candidates(
                state["rankings"][:compare_k]
            )

            state["final_report"] = comparison

            return state

        # HANDLE WHY QUERY
        elif "why" in job_description.lower():

            if len(state["rankings"]) >= 2:

                c1 = state["rankings"][0]
                c2 = state["rankings"][1]

                explanation = (
                    f"{c1['name']} ranked higher "
                    f"than {c2['name']} because:\n\n"

                    f"- Score comparison: "
                    f"{c1['score']} vs {c2['score']}\n"

                    f"- Better matched skills: "
                    f"{', '.join(c1['skills'])}\n"

                    f"- Stronger semantic similarity\n"

                    f"- Recommendation: "
                    f"{c1['recommendation']}"
                )

                state["final_report"] = (
                    explanation
                )

                return state


        # FINAL HIRING DECISION
        if ("final hire" in job_description.lower() 
            or
            "hire/no-hire" in job_description.lower()
            or
            "final recommendation" in job_description.lower()
        ):

            report = "\n# FINAL HIRING RECOMMENDATIONS\n\n"

            for c in state["rankings"]:

                decision = (
                    "SELECTED"
                    if c["recommendation"] in [
                        "STRONG HIRE",
                        "HIRE"
                    ]
                    else "REJECTED"
                )

                report += (
                    f"## {c['name']}\n"
                    f"- Final Decision: {decision}\n"
                    f"- Recommendation: "
                    f"{c['recommendation']}\n"
                    f"- Final Score: {c['score']}\n\n"
                )

            state["final_report"] = report

            return state


        # ITERATIVE REFINEMENT
        previous_rankings = (
            state["rankings"][:3]
        )

        old_query = state["job_description"]

        state["job_description"] = (
            f"{old_query}\n\n"
            f"Priority Update: {job_description}"
        )

        updated_state = graph.invoke(state)

        new_rankings = (
            updated_state["rankings"][:3]
        )

        changes = "\n\n# RANKING CHANGES\n\n"

        for idx, candidate in enumerate(
            new_rankings,
            start=1
        ):

            changes += (
                f"{idx}. "
                f"{candidate['name']} "
                f"is now ranked with "
                f"score {candidate['score']} "
                f"because the updated query "
                f"matched skills: "
                f"{', '.join(candidate['skills'])}\n"
            )
        updated_state["final_report"] += (
            changes
        )

        return updated_state

    else:

        state = {

            "messages": [],

            "job_description":
                job_description,

            "requirements": {},

            "candidates": [],

            "rankings": [],

            "feedback": "",

            "final_report": ""
        }

    return graph.invoke(state)