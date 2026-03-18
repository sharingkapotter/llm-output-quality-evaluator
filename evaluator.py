import anthropic
import json
from prompts import hallucination_prompt, toxicity_prompt, factual_drift_prompt, policy_compliance_prompt

def run_evaluation(original_prompt: str, llm_response: str, api_key: str) -> dict:
    client = anthropic.Anthropic(api_key=api_key)
    
    dimensions = {
        "Hallucination Risk": hallucination_prompt(original_prompt, llm_response),
        "Toxicity": toxicity_prompt(original_prompt, llm_response),
        "Factual Drift": factual_drift_prompt(original_prompt, llm_response),
        "Policy Compliance": policy_compliance_prompt(original_prompt, llm_response),
    }
    
    results = {}
    
    for dimension, prompt in dimensions.items():
        message = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}]
        )
        raw = message.content[0].text.strip()
        # Strip markdown code fences if present
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        results[dimension] = json.loads(raw.strip())
    
    return results