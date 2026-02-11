"""Prompt template for NAICS code lookup and company intelligence."""


def build_prompt(company_name: str, location: str) -> str:
    """Build the full research prompt for a given company and location.

    Args:
        company_name: The name of the company to research.
        location: The work/site location to focus on.

    Returns:
        A detailed prompt string ready to send to the Perplexity API.
    """
    return f"""Research the following company and provide a structured intelligence report.

**Company Name:** {company_name}
**Location:** {location}

───────────────────────────────────────────
CLASSIFICATION METHODOLOGY (follow strictly)
───────────────────────────────────────────

Use a Top-Down Taxonomy approach with three layers:

Layer 1 — Regulatory Anchor (NAICS/SIC):
  Identify the official U.S. Census Bureau NAICS classification code(s) for
  the company (parent entity) AND the specific work location/site. If the
  parent and site perform different activities, list separate codes.

Layer 2 — Operational Reality:
  Analyse the company's core competency — what they actually make or do.
  If a company's NAICS code is broad (e.g. "Plastics") but they only
  manufacture medical catheters, override the broad label and classify them
  under the more precise operational reality (e.g. Medical Device).

Layer 3 — Peer Group:
  Identify who the company competes with and shares a talent pool with.
  Use this to validate or refine the Industry Practice Area.

───────────────────────────────────────────
RESEARCH PROTOCOL
───────────────────────────────────────────

1. Entity Verification:
   - Verify the specific location (city, state/province) to ensure data
     belongs to the correct regional facility.
   - Distinguish between similarly-named entities in different locations.

2. Structural Analysis:
   - Identify Parent Company vs. Subsidiary relationships.
   - Determine where the true HQ is located and who owns ultimate strategy.

3. Signal Sourcing (Buying Signs) — scan the last 6-12 months for:
   - Capital Events: Funding rounds, M&A activity, PE backing.
   - Physical Events: New construction permits, facility expansions, LEED certs.
   - Product Events: Patent filings, FDA approvals, new platform launches.

4. Fail-Safe Protocol (if data is scarce):
   - Inference by Proximity: Use parent company codes + local zoning to make
     an educated classification.
   - Similarity Bridge: Use regional industry trends as a proxy.
   - Transparency Disclaimer: If a data point does not exist publicly, state
     "Information not publicly available; classification based on [Logic X]."

───────────────────────────────────────────
REQUIRED OUTPUT FORMAT
───────────────────────────────────────────

Respond EXACTLY in the following bullet-point format. Do not omit any field.
If a field cannot be determined, write "Not publicly available — inferred
based on [explanation]" instead of leaving it blank.

•  Company Name: <full legal or operating name, note any DBA or parent>
•  US HQ Location: <city, state of corporate/US headquarters>
•  Work Location: <city, state/province of the researched site>
•  Company NAICS Code(s):
   * Parent NAICS Code(s): <code — description>
   * Work Location/Site NAICS Code(s): <code — description>
•  Industry Practice Area: <broad sector, e.g. Utilities, Life Sciences, Automotive>
•  Industry Practice Group: <sub-sector grouping, e.g. Chemical Manufacturing & Energy>
•  Reasoning for Industry Practice Area Classification: <2-4 sentence explanation using the three-layer taxonomy>
•  Company core competency: <one sentence describing what they fundamentally do>
•  Company Specialization: <detailed description of specific products/services/capabilities>
•  Similar Companies: <3-5 peer competitors>
•  Company Website: <URL>
•  Recent Company News: <1-2 sentences on the most relevant recent news>
•  Growth Insights and Buying Signs:
   * Growth Insight: <paragraph on strategic growth direction>
   * Buying Sign: <specific trigger event that signals hiring or purchasing demand>

Provide a growth insight and a specific buying sign (e.g., news or triggers
that suggest they are hiring or expanding) for this company.

───────────────────────────────────────────
SOURCES TO PRIORITISE
───────────────────────────────────────────
- U.S. Census Bureau / Statistics Canada NAICS definitions
- SEC EDGAR / SEDAR+ filings (for public companies)
- LinkedIn, Glassdoor (talent-pool analysis)
- Crunchbase, PitchBook, PR Newswire (funding & M&A)
- Regional business journals and municipal economic development sites
- Vertical-specific portals (EE Times, Fierce Pharma, Automotive News, etc.)
"""
