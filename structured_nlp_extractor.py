from typing import List, Literal
from pydantic import BaseModel, Field, field_validator
import instructor

class ReviewAuthenticityAudit(BaseModel):
    """Schema enforcing deterministic, validated NLP review auditing."""
    sentiment: Literal["positive", "negative", "neutral"]
    authenticity_score: float = Field(..., ge=0.0, le=1.0, description="Confidence score from 0 to 1")
    red_flags: List[str] = Field(default_factory=list, description="Detected linguistic or repetitive anomalies")
    summary: str = Field(..., min_length=10, max_length=200)

    @field_validator("red_flags")
    @classmethod
    def clean_flags(cls, v: List[str]) -> List[str]:
        return [flag.strip() for flag in v if flag.strip()]

def audit_review(review_text: str, model: str = "openai/gpt-4o-mini") -> ReviewAuthenticityAudit:
    client = instructor.from_provider(model)
    return client.chat.completions.create(
        response_model=ReviewAuthenticityAudit,
        max_retries=3,
        messages=[
            {
                "role": "system",
                "content": "You are an NLP quality-assurance auditor. Extract structured authenticity signals."
            },
            {"role": "user", "content": review_text}
        ],
    )

if __name__ == "__main__":
    sample = "BEST PRODUCT EVER!! Buy now!! 10/10 life changing item works magic!!"
    result = audit_review(sample)
    print(result.model_dump_json(indent=2))