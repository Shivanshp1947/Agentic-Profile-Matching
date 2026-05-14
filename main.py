from agents.graph_builder import build_graph

graph = build_graph()

print("\nAgentic Profile Matching System\n")

while True:

    jd = input(
        "\nEnter Job Description "
        "(or type exit):\n"
    )

    if jd.lower() == "exit":
        break

    initial_state = {
        "messages": [],
        "job_description": jd,
        "requirements": {},
        "candidates": [],
        "rankings": [],
        "feedback": "",
        "final_report": ""
    }

    result = graph.invoke(initial_state)

    print("\nFINAL REPORT")
    print("=" * 50)

    print(result["final_report"])

    feedback = input(
        "\nRefine search? "
        "(example: prioritize Node.js)\n"
    )

    if feedback.strip():

        updated_jd = jd + " " + feedback

        updated_state = {
            "messages": [],
            "job_description": updated_jd,
            "requirements": {},
            "candidates": [],
            "rankings": [],
            "feedback": feedback,
            "final_report": ""
        }

        updated_result = graph.invoke(
            updated_state
        )

        print("\nUPDATED RESULTS")
        print("=" * 50)

        print(updated_result["final_report"])