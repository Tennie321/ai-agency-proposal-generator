#!/usr/bin/env python3
"""
AI Agency Proposal & SOW Generator
Generates professional Statements of Work, pricing proposals, and project
scoping documents for AI automation agencies. Zero external dependencies.

Usage:
  python 2026-07-13_ai_agency_proposal_generator.py [command] [options]

Commands:
  generate   - Create a full proposal for a client
  templates  - List available proposal templates
  sample     - Generate a sample proposal for demo purposes

Pricing: Standalone $14, Bundle $37
"""

import json
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

# Templates database
PROPOSAL_TEMPLATES = {
    "ai-automation-pilot": {
        "name": "AI Automation Pilot Program",
        "audience": "SMBs testing AI automation for the first time",
        "duration_weeks": 4,
        "description": "Low-risk 4-week engagement to demonstrate AI automation ROI",
        "deliverables": [
            "Current workflow audit & automation opportunity assessment",
            "1 core workflow automated (chosen from 3 options)",
            "AI assistant/tool configured for the business",
            "Staff training session (2 hours)",
            "ROI impact report with measurable results",
        ],
        "pricing_tiers": {
            "starter": {"price": 2497, "label": "Starter Pilot", "desc": "Single workflow automation", "includes": ["1 workflow automated", "2h training", "30-day support"]},
            "growth": {"price": 4997, "label": "Growth Pilot", "desc": "Multi-workflow automation", "includes": ["3 workflows automated", "4h training", "60-day support"]},
            "enterprise": {"price": 9997, "label": "Enterprise Pilot", "desc": "Full process overhaul", "includes": ["5 workflows automated", "8h training", "90-day support + SLA"]},
        },
    },
    "ai-saas-stack": {
        "name": "AI SaaS Stack Implementation",
        "audience": "Growing SaaS companies needing AI integration",
        "duration_weeks": 8,
        "description": "End-to-end AI tool stack deployment for SaaS platforms",
        "deliverables": [
            "SaaS architecture review & AI integration roadmap",
            "Custom AI chatbot/assistant implementation",
            "Automated customer onboarding sequence",
            "Analytics dashboard with AI-driven insights",
            "API integrations (CRM, Support, Marketing tools)",
            "Documentation & knowledge base setup",
            "Team training & handoff",
        ],
        "pricing_tiers": {
            "core": {"price": 14997, "label": "Core", "desc": "Essential AI stack setup", "includes": ["1 AI assistant", "2 API integrations", "Onboarding sequence", "Documentation"]},
            "scale": {"price": 24997, "label": "Scale", "desc": "Full-stack AI deployment", "includes": ["3 AI assistants", "5 API integrations", "Full analytics", "Team training"]},
            "transform": {"price": 49997, "label": "Transform", "desc": "Complete AI transformation", "includes": ["Unlimited assistants", "Unlimited APIs", "Custom dashboards", "Ongoing support"]},
        },
    },
    "content-ai-agency": {
        "name": "AI Content Agency Package",
        "audience": "Marketing agencies scaling content production",
        "duration_weeks": 6,
        "description": "AI-powered content production system for marketing agencies",
        "deliverables": [
            "Content strategy audit & AI opportunity analysis",
            "Custom AI content brief generator setup",
            "Multi-channel content automation (blog, social, email)",
            "Content repurposing pipeline (1:10 ratio)",
            "SEO optimization engine configuration",
            "Performance analytics & A/B testing framework",
            "Team training & SOP documentation",
        ],
        "pricing_tiers": {
            "essential": {"price": 7997, "label": "Essential", "desc": "Basic AI content pipeline", "includes": ["2 channels", "Content brief generator", "Repurposing pipeline", "Basic analytics"]},
            "professional": {"price": 14997, "label": "Professional", "desc": "Full content automation suite", "includes": ["4 channels", "SEO engine", "A/B testing", "Team training"]},
            "enterprise": {"price": 29997, "label": "Enterprise", "desc": "Agency-scale content factory", "includes": ["Unlimited channels", "White-label reports", "Dedicated support", "API access"]},
        },
    },
    "ai-workflow-automation": {
        "name": "Custom Workflow Automation Suite",
        "audience": "Operations-heavy businesses seeking efficiency",
        "duration_weeks": 6,
        "description": "Bespoke automation system for repetitive business processes",
        "deliverables": [
            "Full process discovery & documentation",
            "Priority matrix of automatable workflows",
            "Custom automation scripts & integrations",
            "Automated reporting & alerting system",
            "Error handling & fallback procedures",
            "Performance benchmarks & monitoring setup",
            "Staff training & transition support",
        ],
        "pricing_tiers": {
            "lean": {"price": 5997, "label": "Lean", "desc": "3 core workflows automated", "includes": ["3 workflows", "Basic monitoring", "Documentation", "2h training"]},
            "balanced": {"price": 12997, "label": "Balanced", "desc": "8 workflows + analytics", "includes": ["8 workflows", "Analytics dashboard", "Alerting system", "4h training"]},
            "comprehensive": {"price": 24997, "label": "Comprehensive", "desc": "Unlimited workflows + SLA", "includes": ["Unlimited workflows", "Full monitoring + SLA", "Custom dashboards", "Ongoing support"]},
        },
    },
    "ai-customer-support": {
        "name": "AI Customer Support System",
        "audience": "E-commerce & service businesses with high support volume",
        "duration_weeks": 5,
        "description": "AI-powered support automation reducing response time by 70%+",
        "deliverables": [
            "Support ticket analysis & automation strategy",
            "AI chatbot for first-line support (24/7)",
            "Auto-ticketing & routing system",
            "Knowledge base AI integration",
            "Sentiment analysis & escalation logic",
            "Performance dashboard & CSAT tracking",
        ],
        "pricing_tiers": {
            "essential": {"price": 3997, "label": "Essential", "desc": "Basic support automation", "includes": ["1 chatbot", "Ticket routing", "Knowledge base", "Dashboard"]},
            "professional": {"price": 7997, "label": "Professional", "desc": "Full support automation suite", "includes": ["Multi-channel chatbot", "Sentiment analysis", "Escalation logic", "CSAT tracking"]},
            "enterprise": {"price": 19997, "label": "Enterprise", "desc": "Enterprise-grade support system", "includes": ["Custom AI agents", "Predictive support", "SLA management", "White-label"]},
        },
    },
}

INDUSTRY_PROFILES = {
    "e-commerce": {"name": "E-Commerce & Retail", "budget": "$15k-$50k", "best": "ai-customer-support",
                   "pains": ["Cart abandonment", "Inventory management", "Customer support volume", "Personalization at scale"]},
    "saas": {"name": "SaaS & Technology", "budget": "$25k-$100k", "best": "ai-saas-stack",
             "pains": ["User onboarding", "Churn reduction", "Feature adoption", "Support ticket volume"]},
    "healthcare": {"name": "Healthcare & Telemedicine", "budget": "$20k-$80k", "best": "ai-workflow-automation",
                   "pains": ["Patient scheduling", "HIPAA compliance", "Record management", "Patient communication"]},
    "real-estate": {"name": "Real Estate & Property", "budget": "$10k-$40k", "best": "ai-automation-pilot",
                    "pains": ["Lead follow-up", "Property matching", "Document processing", "Client communication"]},
    "professional-services": {"name": "Professional Services", "budget": "$15k-$60k", "best": "ai-workflow-automation",
                              "pains": ["Billable hour tracking", "Document generation", "Client intake", "Compliance reporting"]},
    "marketing-agency": {"name": "Marketing Agencies", "budget": "$10k-$30k", "best": "content-ai-agency",
                         "pains": ["Content velocity", "Client reporting", "Campaign optimization", "Resource allocation"]},
    "education": {"name": "Education & EdTech", "budget": "$10k-$40k", "best": "ai-automation-pilot",
                  "pains": ["Student assessment", "Content personalization", "Admin workload", "Enrollment management"]},
    "financial-services": {"name": "Financial Services", "budget": "$30k-$120k", "best": "ai-saas-stack",
                           "pains": ["Regulatory compliance", "Fraud detection", "Customer onboarding", "Report generation"]},
}


def line(ch="=", w=68):
    """Return a horizontal rule."""
    return ch * w


def header(text, ch="=", w=68):
    """Return a section header."""
    return f"\n{line(ch, w)}\n  {text}\n{line(ch, w)}\n"


def generate_proposal(client_name, company_name, template_key, tier_key, industry=None, custom_notes=""):
    """Generate a full proposal document as text."""
    tmpl = PROPOSAL_TEMPLATES.get(template_key)
    if not tmpl:
        return "Error: Invalid template key. Use 'templates' command to see available options."

    tiers = tmpl["pricing_tiers"]
    tier = tiers.get(tier_key)
    if not tier:
        keys = ", ".join(tiers.keys())
        return f"Error: Invalid tier '{tier_key}' for this template. Available: {keys}"

    ind = INDUSTRY_PROFILES.get(industry, {"name": industry or "General", "budget": "Custom", "pains": ["Operational inefficiency"]})

    today = datetime.now()
    start = today + timedelta(days=14)
    end = start + timedelta(weeks=tmpl["duration_weeks"])
    pid = f"PROP-{today.strftime('%Y%m%d')}-{template_key[:4].upper()}-{tier_key[:3].upper()}"

    doc = f"""{line()}
  AI AGENCY PROPOSAL & STATEMENT OF WORK
{line()}

  Proposal ID:   {pid}
  Date:          {today.strftime('%B %d, %Y')}
  Valid Until:   {(today + timedelta(days=30)).strftime('%B %d, %Y')}

{header('CLIENT INFORMATION', '-')}

  Client:   {client_name}
  Company:  {company_name}
  Industry: {ind['name']}

{header('EXECUTIVE SUMMARY', '-')}

  We are pleased to present this proposal for the implementation
  of our {tmpl['name']} at {company_name}. This engagement
  addresses key challenges in the {ind['name']} space:

"""
    for p in ind["pains"][:3]:
        doc += f"    * {p}\n"

    doc += f"""
  Over {tmpl['duration_weeks']} weeks, we will deliver a complete
  {tmpl['description'].lower()} tailored to your needs.

{header('SCOPE & DELIVERABLES', '-')}

  Duration:     {tmpl['duration_weeks']} weeks
  Start Date:   {start.strftime('%B %d, %Y')}
  Completion:   {end.strftime('%B %d, %Y')}

  Deliverables:
"""
    for i, d in enumerate(tmpl["deliverables"], 1):
        doc += f"    {i}. {d}\n"

    doc += f"""
{header('PHASED APPROACH', '-')}

  Phase 1: Discovery & Planning (Week 1-2)
    * Stakeholder interviews and current-state analysis
    * Technology stack audit and integration mapping
    * Success metrics definition and KPI baselines
    * Detailed project roadmap

  Phase 2: Implementation (Week 3-{tmpl['duration_weeks'] - 1})
    * Core system configuration and development
    * Integration with existing tools and workflows
    * Testing and quality assurance
    * Iterative feedback and refinement

  Phase 3: Deployment & Training (Week {tmpl['duration_weeks']})
    * Production deployment and go-live support
    * Staff training and knowledge transfer
    * Documentation handoff
    * Post-launch support period

{header('PRICING -- ' + tier['label'].upper(), '-')}

  Package:      {tier['label']}
  Description:  {tier['desc']}
  Investment:   ${tier['price']:,}
  Terms:        50% upfront, 25% at midpoint, 25% upon completion

  Includes:
"""
    for inc in tier["includes"]:
        doc += f"    + {inc}\n"

    doc += f"""
{header('TIER COMPARISON', '-')}

"""
    for tk, tv in tiers.items():
        marker = ">> SELECTED" if tk == tier_key else "   Available"
        doc += f"  {tv['label']:20s} ${tv['price']:>6,}  -- {tv['desc']:40s} {marker}\n"

    highest = max(t["price"] for t in tiers.values())
    if tier["price"] < highest:
        savings = round((1 - tier["price"] / highest) * 100)
        doc += f"\n  You save {savings}% versus the top-tier option.\n"

    doc += f"""
{header('BUSINESS CASE', '-')}

  {ind['name']} companies typically realize:
    * 40-60% reduction in manual process time
    * 3-5x ROI within the first 6 months
    * 70%+ improvement in response times
    * 25-40% reduction in operational costs

  Typical budget for this engagement: {ind['budget']}

"""

    if custom_notes:
        doc += f"""{header('CUSTOM NOTES', '-')}

  {custom_notes}

"""

    doc += f"""{header('TERMS', '-')}

  * Valid for 30 days from {today.strftime('%B %d, %Y')}
  * Payment: Net-15 on each milestone invoice
  * Scope changes require a signed change order
  * IP transfers upon final payment
  * NDA/DPA available on request
  * SLA: 24-hour response during business days

{header('NEXT STEPS', '-')}

  1. Review this proposal with stakeholders
  2. Schedule a discovery call to finalize scope
  3. Sign engagement letter and submit initial deposit
  4. We begin Phase 1 within 2 weeks of signing

  We look forward to partnering with {company_name} on this
  automation journey.

  -- Your AI Automation Agency Partner

{line()}
  Generated by AI Agency Proposal Generator
  www.ai-revenue-toolkit.com
{line()}
"""
    return doc


def list_templates():
    """Print available templates."""
    out = []
    out.append(line())
    out.append("  AI AGENCY PROPOSAL GENERATOR -- AVAILABLE TEMPLATES")
    out.append(line())
    for key, t in PROPOSAL_TEMPLATES.items():
        out.append(f"\n  [{key}]")
        out.append(f"  {t['name']}")
        out.append(f"  --" * 20)
        out.append(f"  Audience:    {t['audience']}")
        out.append(f"  Duration:    {t['duration_weeks']} weeks")
        out.append(f"  Description: {t['description']}")
        out.append(f"  Pricing:")
        for tk, tv in t['pricing_tiers'].items():
            out.append(f"    ${tv['price']:>6,}  {tv['label']:15s} {tv['desc']}")
    out.append(f"\n{line()}")
    out.append("\nQuick start:\n  python proposal_generator.py generate \\\n    --client 'Name' --company 'Co' \\\n    --template ai-automation-pilot --tier growth --industry e-commerce")
    print("\n".join(out))


def list_industries():
    """Print industry profiles."""
    out = []
    out.append(line())
    out.append("  INDUSTRY PROFILES")
    out.append(line())
    for key, ind in INDUSTRY_PROFILES.items():
        out.append(f"\n  [{key}] {ind['name']}")
        out.append(f"  Budget:     {ind['budget']}")
        out.append(f"  Recommend:  {ind['best']}")
        out.append(f"  Pain Points: {', '.join(ind['pains'])}")
    print("\n".join(out))


def generate_sample():
    """Generate a demo proposal."""
    print(generate_proposal(
        "Sarah Mitchell", "NovaTech Solutions",
        "ai-saas-stack", "scale", "saas",
        "NovaTech processes 2,500+ support tickets monthly with 72-hour avg response time. Target: reduce to under 4 hours."
    ))


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        print("Commands: generate, templates, industries, sample")
        print("Try: python proposal_generator.py templates")
        return

    cmd = args[0]

    def get_arg(flag, default=None):
        for i, a in enumerate(args):
            if a == flag and i + 1 < len(args):
                return args[i + 1]
        return default

    if cmd == "templates":
        list_templates()
    elif cmd == "industries":
        list_industries()
    elif cmd == "sample":
        generate_sample()
    elif cmd == "generate":
        client = get_arg("--client") or get_arg("-c") or "Client Name"
        company = get_arg("--company") or get_arg("-co") or "Company Inc."
        template = get_arg("--template") or get_arg("-t") or "ai-automation-pilot"
        tier = get_arg("--tier") or get_arg("-tr") or "starter"
        industry = get_arg("--industry") or get_arg("-i") or ""
        notes = get_arg("--notes") or get_arg("-n") or ""
        result = generate_proposal(client, company, template, tier, industry, notes)

        if get_arg("--save") or get_arg("-s"):
            safe = company.lower().replace(" ", "_")
            fname = f"{datetime.now().strftime('%Y%m%d')}_proposal_{safe}_{template[:4]}_{tier[:3]}.txt"
            with open(fname, "w") as f:
                f.write(result)
            print(f"Saved to: {fname}")
        else:
            print(result)
    else:
        print(f"Unknown: {cmd}")
        print(__doc__)


if __name__ == "__main__":
    main()
