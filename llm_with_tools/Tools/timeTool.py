from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from langchain_core.tools import tool
from pydantic import BaseModel, Field

class TimeInput(BaseModel):
    timezone: str = Field(description="IANA time zone, e.g. 'America/New_York' or 'Pacific/Auckland' ")

@tool(args_schema=TimeInput)
def get_current_time(timezone:str):
    """Return current time for the given time zone"""
    try:
        tz = ZoneInfo(timezone)#convert the string llm passes in (e.g.,"pacific/Auckland") inot a time zone object,
        #using the IANA time zone database.
    except (ZoneInfoNotFoundError, ValueError):
        return f"Error: '{timezone}' is not a valid IANA time zone. Use e.g. 'Asia/Karachi'."
    return datetime.now(tz).strftime("%H:%M:%S")


