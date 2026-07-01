def build_prompt(product_idea):

    return f"""
You are a Senior Product Manager and Software Architect.

Given the following software idea:

{product_idea}

Generate the following sections.

## Functional Requirements

List 5-8 functional requirements.

Use IDs:

FR-001

FR-002

...

---

## User Stories

Use the format:

As a...

I want...

So that...

---

## Acceptance Criteria

Use Given / When / Then.

---

## Test Cases

For every major feature include:

Test ID

Description

Expected Result

Return everything in clean Markdown.
"""