from langchain.prompts import PromptTemplate

def get_prompt_template():
    return PromptTemplate(
        input_variables=["user_input"],
        template="Respond in a natural and friendly way: {user_input}"
    )