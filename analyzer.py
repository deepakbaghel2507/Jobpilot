import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from models import JobDescription


# Load environment variables
load_dotenv()


# Create the LLM
model = ChatOpenAI(
    model="agnes-2.0-flash",
    base_url="https://router.bynara.id/v1",
    api_key=os.getenv("NARA_API_KEY"),
    temperature=0
)


# Tell the LLM to return the response in our JobDescription format
structured_model = model.with_structured_output(JobDescription)


SYSTEM_PROMPT = """
You are a job description analyzer.

Read the job description and extract the important information
into the required structured format.

Follow these rules:
- Only use information that is actually mentioned in the job description.
- Do not make up or assume anything.
- If something is missing, return null or an empty list.
- Group technical skills into the correct categories.
- Keep responsibilities and qualifications separate.
- Extract minimum and maximum experience if mentioned.
- Keep skill names short and clear.
- Follow the JobDescription schema exactly.
"""


def analyze_jd(jd_text: str) -> JobDescription:
    """Analyze a job description and return structured information."""

    prompt = f"""
{SYSTEM_PROMPT}

Here is the job description:

{jd_text}
"""

    return structured_model.invoke(prompt)