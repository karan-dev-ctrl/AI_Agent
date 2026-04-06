def build_experiment_prompt(product: str, goal: str, segment: str, channel: str) -> str:
    return f"""
You are an AI Operations assistant for a freemium growth team at a company like Gen.

Context:
- Product: {product}
- Goal: {goal}
- User segment: {segment}
- Channel: {channel}

Generate exactly 3 growth experiments.

For each experiment, use this exact format:

## Experiment 1
**Title:** ...
**Type:** ...
**Hypothesis:** ...
**Why it may work:** ...
**Execution steps:**
- ...
- ...
- ...
**Success metric:** ...
**Impact:** Low / Medium / High
**Effort:** Low / Medium / High

## Experiment 2
(same format)

## Experiment 3
(same format)

Rules:
- Keep it practical and concise
- Focus on free-to-paid conversion
- Avoid generic advice
- Avoid long paragraphs
- Make the ideas realistic for Avast, AVG, or CCleaner
"""


def build_content_prompt(selected_experiment: str) -> str:
    return f"""
You are helping a freemium growth team create content for this experiment:

{selected_experiment}

Return the result in this exact format:

## Email Subject Lines
- ...
- ...
- ...

## Email Body Variant 1
...

## Email Body Variant 2
...

## In-App Message Variant 1
...

## In-App Message Variant 2
...

## CTA Options
- ...
- ...
- ...

Rules:
- Keep copy short
- Make it realistic for a freemium cybersecurity or utility product
- Focus on clarity and conversion
- Avoid aggressive marketing language
"""


def build_ops_prompt(selected_experiment: str) -> str:
    return f"""
You are helping a freemium growth team operationalize this experiment:

{selected_experiment}

Return the result in this exact format:

## Launch Checklist
- ...
- ...
- ...

## KPI Plan
- KPI: ...
  Why it matters: ...
- KPI: ...
  Why it matters: ...
- KPI: ...
  Why it matters: ...

## Stakeholder Summary
**Product:** ...
**Marketing:** ...
**Engineering:** ...

## Business Impact Summary
...

Rules:
- Keep it simple and practical
- Focus on speed, quality, conversion, and revenue
- Avoid long paragraphs
"""

def build_summary_prompt(goal: str, segment: str, product: str) -> str:
    return f"""
You are writing a short executive summary for a freemium growth team.

Context:
- Product: {product}
- Goal: {goal}
- User segment: {segment}

Write:
1. Problem summary
2. Why this user segment matters
3. What kind of experiments are most relevant
4. Expected business value

Keep it under 150 words.
Make it sound like an internal business note.
"""