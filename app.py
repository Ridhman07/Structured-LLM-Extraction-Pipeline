import json
import streamlit as st
from structured_nlp_extractor import ReviewAuthenticityAudit, audit_review

st.set_page_config(page_title="Structured NLP Review Auditor", page_icon="🔍", layout="centered")

st.title("🔍 Structured LLM Extraction & Review Auditor")
st.caption("Enforcing deterministic Pydantic schemas & self-healing validation loops on unstructured text.")

with st.sidebar:
    st.header("Configuration")
    mode = st.radio("Execution Mode", ["Demo Preview (No API Key)", "Live OpenAI Inference"])
    api_key = ""
    if mode == "Live OpenAI Inference":
        api_key = st.text_input("OpenAI API Key", type="password", placeholder="sk-...")
    model_name = st.selectbox("Model", ["openai/gpt-4o-mini", "openai/gpt-4o"])

sample_text = st.text_area(
    "Enter unstructured product review or text to audit:",
    value="BEST PRODUCT EVER!! Buy now!! 10/10 life changing item works magic!! Click link in bio!!",
    height=130,
)

if st.button("Run Pydantic Schema Extraction", type="primary"):
    if not sample_text.strip():
        st.warning("Please enter some text to analyze.")
    elif mode == "Demo Preview (No API Key)":
        demo_output = ReviewAuthenticityAudit(
            sentiment="positive",
            authenticity_score=0.14,
            red_flags=[
                "Excessive punctuation and all-caps hyperbole",
                "Generic praise lacking specific product attributes",
                "Promotional call-to-action ('Click link in bio')"
            ],
            summary="Highly promotional review exhibiting strong synthetic spam indicators."
        )
        st.success("Validated against `ReviewAuthenticityAudit` Pydantic schema!")
        st.json(json.loads(demo_output.model_dump_json()))
    else:
        if not api_key:
            st.error("Please enter an OpenAI API key in the sidebar.")
        else:
            import os
            os.environ["OPENAI_API_KEY"] = api_key
            with st.spinner("Validating LLM output against Pydantic schema..."):
                try:
                    result = audit_review(sample_text, model=model_name)
                    st.success("Schema validation passed!")
                    st.json(json.loads(result.model_dump_json()))
                except Exception as e:
                    st.error(f"Extraction error: {e}")

with st.expander("View Enforced Pydantic Schema"):
    st.code(
        """class ReviewAuthenticityAudit(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"]
    authenticity_score: float = Field(..., ge=0.0, le=1.0)
    red_flags: List[str]
    summary: str = Field(..., min_length=10, max_length=200)""",
        language="python",
    )