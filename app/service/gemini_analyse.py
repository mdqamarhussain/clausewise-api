import json

from google import genai

from service.prompt import CONTRACT_ANALYSIS_PROMPT
from models import AnalysisResult, ClauseAnalysis, RiskFlag
from config import GEMINI_API_KEY


client = genai.Client(
    api_key=GEMINI_API_KEY
)


async def analyze_contract(contract_id: str, text_content: str):

    prompt = CONTRACT_ANALYSIS_PROMPT.format(
        contract_text=text_content[:15000]
    )

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt
    )

    response_text = interaction.output_text

    print("Raw response from Gemini:")
    print(response_text)


    # Remove markdown formatting if Gemini returns ```json ... ```
    cleaned = response_text.strip()

    if cleaned.startswith("```json"):
        cleaned = cleaned[7:]

    if cleaned.startswith("```"):
        cleaned = cleaned[3:]

    if cleaned.endswith("```"):
        cleaned = cleaned[:-3]

    cleaned = cleaned.strip()


    try:
        analysis_data = json.loads(cleaned)

    except json.JSONDecodeError:
        raise ValueError(
            "Gemini returned invalid JSON:\n"
            f"{response_text}"
        )
        
    # key_clauses = []
    # for clause in analysis_data.get("key_clauses", []):
    #     obj = ClauseAnalysis(**clause)
    #     key_clauses.append(obj)


    key_clauses = [
        ClauseAnalysis(**clause)
        for clause in analysis_data.get("key_clauses", [])
    ]


    risk_flags = [
        RiskFlag(**risk)
        for risk in analysis_data.get("risk_flags", [])
    ]


    result = AnalysisResult(
        contract_id=contract_id,
        summary=analysis_data.get("summary", ""),
        contract_type=analysis_data.get(
            "contract_type",
            "Unknown"
        ),
        key_clauses=key_clauses,
        risk_flags=risk_flags,
        overall_risk_level=analysis_data.get(
            "overall_risk_level",
            "low"
        ),
        recommendations=analysis_data.get(
            "recommendations",
            []
        ),
    )


    return result