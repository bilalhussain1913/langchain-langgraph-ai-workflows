from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage
from langgraph.graph import StateGraph, START, END, MessagesState
import asyncio
from langchain_core.tools import tool
from Tools.calculator import calculator
from Tools.timeTool import get_current_time
from langgraph.prebuilt import ToolNode, tools_condition
import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[logging.FileHandler("agent.log", encoding="utf-8"),logging.StreamHandler()]
)
logger = logging.getLogger("agent")
from datetime import datetime, timedelta, timezone

llm = ChatOllama(model = "llama3.2:3b", temperature = 0.5)
tools = [calculator, get_current_time]
llm_with_tools = llm.bind_tools(tools)
#chatbot state

class ChatState(MessagesState):
    pass

def chat_node(state: ChatState):
    messages = []
    sys_message = [SystemMessage(content="You are an ai agent perform the task gaven by user if needs tools call the tool and also mention name of the call tool in last message.")]
    human = state["messages"]
    messages = sys_message + human
    start_time = datetime.now(timezone.utc)
    logger.info("chat_node statred | messages=%d",len(messages))
    try:
        response = llm_with_tools.invoke(messages)
        elapsed  = (datetime.now(timezone.utc)-start_time).total_seconds()
        logger.info("llm responded | latency=%.2fs | tool_calls=%s",elapsed, response.tool_calls )
        logging.debug("full response: %s", response)
        return {"messages": [response]}
    
    except Exception:
        logger.exception("chat_node failed")
        raise

tool_node = ToolNode(tools=tools)
#graph builder
builder = StateGraph(ChatState)

#add node
builder.add_node("chat_node", chat_node)
builder.add_node("tools",tool_node)
#add edge
builder.add_edge(START, "chat_node")
builder.add_conditional_edges("chat_node",tools_condition)
builder.add_edge("tools","chat_node")

#graph
graph = builder.compile()

while True:
    user_input = input("What is in your mind:   ")
    if user_input.strip().lower() in ["quite", "exit"]:
        break
    try:
        response = graph.invoke({"messages": [HumanMessage(content=user_input)]})
        print(response["messages"][-1].content)
        human = input("\n are you want to continue conversation yes/no: \n")
        if human.strip().lower() == "no":
            break
    except Exception as exe:
        print(str(exe))












