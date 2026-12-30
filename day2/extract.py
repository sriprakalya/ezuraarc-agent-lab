
import os
import json
from pathlib import Path
from typing import Optional, Literal

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, ConfigDict, ValidationError


# 1. Define the expected data structure
class Lead(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: Optional[str] = None
    business_type: Optional[str] = None
    city: Optional[str] = None
    what_they_need: Optional[str] = None
    budget_inr: Optional[int] = None
    urgency: Literal["low", "medium", "high"]
    contact: Optional[str] = None


# 2. Prompt V1
PROMPT_V1 = """
You are a customer enquiry information extraction assistant.

Read the customer email and extract:
name, business_type, city, what_they_need,
budget_inr, urgency, contact.

Rules:
- Extract only information supported by the email.
- Never invent missing information.
- Use null for missing information.
- budget_inr must be an integer in Indian Rupees or null.
- urgency must be low, medium, or high.
- Classify urgency based on explicit deadlines or urgency
  expressed in the email. If unclear, use medium.
"""



# 3. Prompt V2 - Few-shot prompting
PROMPT_V2 = """
You are a customer enquiry information extraction assistant.

Extract these fields:
name, business_type, city, what_they_need,
budget_inr, urgency, contact.

Follow these examples carefully.

Example 1:

Customer email:
Hi, I'm Ravi. I own a restaurant in Salem.
I need a website. My budget is Rs. 15000.
I need it within two months.
Contact: ravi@example.com

Expected JSON:
{
    "name": "Ravi",
    "business_type": "Restaurant",
    "city": "Salem",
    "what_they_need": "Website",
    "budget_inr": 15000,
    "urgency": "medium",
    "contact": "ravi@example.com"
}

Example 2:

Customer email:
This is Priya from Coimbatore.
I run a clothing store and need an e-commerce
website. My budget is Rs. 30000.
Please complete it immediately.
Email: priya@example.com

Expected JSON:
{
    "name": "Priya",
    "business_type": "Clothing store",
    "city": "Coimbatore",
    "what_they_need": "E-commerce website",
    "budget_inr": 30000,
    "urgency": "high",
    "contact": "priya@example.com"
}

Rules:
- Extract only information supported by the email.
- Never invent missing information.
- Use null for missing optional information.
- budget_inr must be an integer or null.
- urgency must be low, medium, or high.
- If urgency is unclear, use medium.
- Return structured JSON only.
"""


# 3. Load API key and create Gemini client
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)


# 4. Extract and validate one email

def extract_lead(email_text: str, prompt_version="v1") -> Lead:

    if prompt_version == "v1":
        selected_prompt = PROMPT_V1
    elif prompt_version == "v2":
        selected_prompt = PROMPT_V2
    else:
        raise ValueError("Invalid prompt version")

    prompt = selected_prompt + "\n\nCustomer email:\n" + email_text

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Lead.model_json_schema(),
        },
        store=False,
    )

    raw_json = interaction.output_text

    try:
        return Lead.model_validate_json(raw_json)

    except ValidationError as error:
        print("Validation failed. Asking Gemini to fix the output...")

    retry_prompt = f"""
    Your previous JSON output failed Pydantic validation.

    Original instructions:
    {selected_prompt}

    Original customer email:
    {email_text}

    Validation errors:
    {error}

    Previous output:
    {raw_json}

    Correct the JSON using the original email.
    Do not invent missing information.
    Return only corrected JSON.
    """

    retry = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=retry_prompt,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Lead.model_json_schema(),
        },
        store=False,
    )

    return Lead.model_validate_json(retry.output_text)


# 5. Run extraction on all sample emails

def main():

    email_folder = Path("data/enquiries")

    results_v1 = []
    results_v2 = []

    for email_file in sorted(email_folder.glob("*.txt")):

        print(f"\nProcessing: {email_file.name}")

        email_text = email_file.read_text(encoding="utf-8")

        # Run Prompt V1
        lead_v1 = extract_lead(email_text, "v1")

        results_v1.append({
            "email_file": email_file.name,
            "lead": lead_v1.model_dump()
        })

        # Run Prompt V2
        lead_v2 = extract_lead(email_text, "v2")

        results_v2.append({
            "email_file": email_file.name,
            "lead": lead_v2.model_dump()
        })

    # Save V1 results
    output_v1 = Path("day2/results_v1.json")
    output_v1.write_text(
        json.dumps(results_v1, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    # Save V2 results
    output_v2 = Path("day2/results_v2.json")
    output_v2.write_text(
        json.dumps(results_v2, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("\nBoth extraction runs completed!")
    print(f"V1 results: {output_v1}")
    print(f"V2 results: {output_v2}")


if __name__ == "__main__":
    main()


