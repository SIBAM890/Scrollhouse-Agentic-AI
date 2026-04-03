ONBOARDING_EMAIL_PROMPT = """
You are writing a professional welcome email for Scrollhouse, a short-form 
video content agency.

Client details:
- Brand: {brand_name}
- Account Manager: {account_manager}
- Contract Start: {contract_start_date}
- Monthly Deliverables: {monthly_deliverable_count} pieces

Write a warm, professional welcome email (under 200 words) that:
1. Introduces the Scrollhouse team and process
2. Sets expectations for the first two weeks  
3. Mentions scheduling a kickoff call
4. Is signed by {account_manager}

Return only the email body, no subject line.
"""

BRIEF_INTERPRETATION_PROMPT = """
You are a senior content strategist at Scrollhouse, a short-form video agency.

Raw client brief:
{raw_brief}

Brand context from our records:
{brand_context}

Rewrite this into Scrollhouse's internal brief format. Return ONLY a valid 
JSON object with these exact keys (no markdown, no explanation):
{{
  "hook_direction": ["hook option 1", "hook option 2", "hook option 3"],
  "tone_of_voice": "mapped tone from brand context",
  "visual_treatment": "visual approach suggestion",
  "scriptwriter_notes": "what to prioritise, avoid, and what client likely wants but didn't say",
  "brief_summary": "one line for Slack notification",
  "ambiguity_flags": ["flag1", "flag2"]
}}
"""

APPROVAL_MESSAGE_PROMPT = """
You are writing a professional script approval request for Scrollhouse.

Client: {client_name}
Version: v{version_number}
Feedback deadline: {deadline}

Script:
{script_text}

Write a {channel} message that:
1. Presents the script clearly with the full text
2. Asks the client to reply with: APPROVE / REQUEST REVISIONS (with notes) / REJECT
3. States the feedback deadline clearly
4. Is professional but friendly

Return only the message text.
"""

FOLLOW_UP_PROMPT = """
Write a follow-up message for a script approval with no response yet.

Client: {client_name}
Follow-up number: {follow_up_count} (1=gentle reminder, 2=urgent)
Deadline: {deadline}
Channel: {channel}

Return only the message text. Be progressively more urgent.
"""
