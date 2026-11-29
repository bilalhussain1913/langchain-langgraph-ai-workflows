import numexpr
from langchain_core.tools import tool
from langchain_core.runnables import RunnableConfig
from pydantic import BaseModel, Field

class CalculatorInput(BaseModel):
    expression: str = Field(description="Math expression. Only use numbers and +, -. *, /, %, ()")
@tool(args_schema=CalculatorInput)
def calculator(expression: str) -> float:
    """calculate math expression . use for math, percentage, and calculations"""
    if len(expression) >= 50:
        raise ValueError("expression is to long. support upto 50 characters")
    #Whitelist characters
    allowed_chars = set("0123456789+-*/%. ()")
    if not set(expression) <= allowed_chars:
        raise ValueError(f"Invalid character in expression: {expression}")
    try:
        expression = expression.replace("%","/100")
        return numexpr.evaluate(expression).item()
    except ZeroDivisionError:
        return "Cann't divide by zero"
    
    except Exception as e:
        return f"Error: Invalid math expression {expression}"

