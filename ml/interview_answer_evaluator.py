
import json
import ollama


MODEL_NAME = "llama3.2:3b"


def evaluate_interview_answer(question, answer, skill):
    """
    Evaluate a candidate's interview answer using a local Ollama LLM.

    Returns a dictionary containing the score, strengths,
    weaknesses, feedback, and suggested improved answer.
    """

    prompt = f"""
You are an experienced technical interviewer and career coach.

Evaluate the candidate's interview answer fairly and constructively.

Skill being evaluated: {skill}

Interview question:
{question}

Candidate's answer:
{answer}

Evaluate the answer using these criteria:
1. Technical accuracy
2. Completeness
3. Clarity
4. Practical understanding

Give an overall score from 0 to 100.

Return ONLY valid JSON with this exact structure:
{{
    "score": 0,
    "technical_accuracy": "feedback",
    "completeness": "feedback",
    "clarity": "feedback",
    "strengths": ["strength 1", "strength 2"],
    "improvements": ["improvement 1", "improvement 2"],
    "overall_feedback": "constructive feedback",
    "suggested_answer": "a stronger example answer"
}}

Be honest, specific, beginner-friendly, and constructive.
Do not give a high score to an answer that is incorrect or incomplete.
"""

    response = ollama.generate(
        model=MODEL_NAME,
        prompt=prompt,
        format="json",
        options={
            "temperature": 0.2
        }
    )

    result = json.loads(response["response"])

    score = result.get("score")

    if not isinstance(score, (int, float)) or isinstance(score, bool):
        raise ValueError("The LLM returned an invalid evaluation score.")

    result["score"] = max(0, min(100, score))

    return result


if __name__ == "__main__":
    sample_question = (
        "What is a SQL JOIN and why is it useful?"
    )

    sample_answer = (
        "A SQL JOIN combines rows from two tables using "
        "a related column. For example, we can join a "
        "customers table with an orders table using "
        "customer_id to find which customers placed orders."
    )

    evaluation = evaluate_interview_answer(
        question=sample_question,
        answer=sample_answer,
        skill="SQL"
    )

    print("\nINTERVIEW ANSWER EVALUATION")
    print("=" * 40)
    print(json.dumps(evaluation, indent=4))
