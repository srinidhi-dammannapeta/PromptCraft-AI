
from utils.groq_client import generate_groq_response


def generate_prompt_response(technique, task, example=""):

    if technique == "Zero-Shot":
        prompt = f"""
        Use the Zero-Shot Prompting technique.

        Answer the following request directly without examples.

        Task:
        {task}
        """

    elif technique == "One-Shot":
        prompt = f"""
        Use the One-Shot Prompting technique.

        Follow this single example to understand the expected format
        and style.

        Example:
        {example}

        Now complete the following task:

        {task}
        """

    elif technique == "Few-Shot":
        prompt = f"""
        Use the Few-Shot Prompting technique.

        Study the following example carefully and follow its pattern.

        Examples:
        {example}

        Now complete the following task:

        {task}
        """

    elif technique == "Role-Based":
        prompt = f"""
        Act as a knowledgeable subject expert.

        Provide an accurate, detailed and helpful response.

        Task:
        {task}
        """

    elif technique == "Structured":
        prompt = f"""
        Answer the following task in a well-organized format.

        Use suitable headings, bullet points, numbered lists
        and examples wherever appropriate.

        Task:
        {task}
        """

    else:
        raise ValueError("Invalid prompting technique.")

    response = generate_groq_response(prompt)

    return prompt, response
