from llm import llm


def classifier(state):

    prompt=f"""

Classify this question.

Question:

{state['question']}


Return only:

billing

or

general

"""


    result=llm.invoke(prompt)


    return {

        "category":
        result.content.strip()

    }