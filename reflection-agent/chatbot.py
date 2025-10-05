#  This code is not working with Azure OpenAI. This needs to be fixed.


from typing import Annotated

from langchain.chat_models import init_chat_model
from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

import os
def _get_env_var(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Missing required environment variable '{name}'. Please set it before running the agent."
        )
    return value



class State(TypedDict):
    messages: Annotated[list, add_messages]


graph_builder = StateGraph(State)


from langchain.chat_models import init_chat_model


llm = init_chat_model(
    azure_deployment=_get_env_var("AZURE_OPENAI_CHAT_DEPLOYMENT_NAME"),
    api_version=_get_env_var("AZURE_OPENAI_API_VERSION"),
)


def chatbot(state: State):
    return {"messages": [llm.invoke(state["messages"])]}


# The first argument is the unique node name
# The second argument is the function or object that will be called whenever
# the node is used.
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)
graph = graph_builder.compile()