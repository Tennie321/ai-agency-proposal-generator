# AI Agency Proposal Generator

Generate professional $2,497–$49,997 Statements of Work and proposals for AI automation agencies. Zero dependencies — runs on any machine with Python 3.

## Features

- **5 proposal templates**: AI Automation Pilot, AI SaaS Stack, Content Agency, Workflow Automation, AI Customer Support
- **8 industry profiles**: Each with tailored pain points, budget ranges, and recommended templates
- **15 pricing tiers**: Starter through enterprise pricing for every template
- **Full SOW output**: Executive summary, deliverables, phased approach, pricing comparison, business case, terms
- **Zero dependencies**: Pure Python 3 — no pip install required

## Quick Start

```bash
# Generate a proposal
python proposal_generator.py generate \
    --client "Alex Chen" \
    --company "BrightPath Digital" \
    --template content-ai-agency \
    --tier professional \
    --industry marketing-agency

# List all templates
python proposal_generator.py templates

# List all industries
python proposal_generator.py industries

# Generate sample
python proposal_generator.py sample

# Save to file
python proposal_generator.py generate --client "Name" --company "Co" --template ai-saas-stack --tier scale --save
```

## Templates

| Template | Duration | Price Range | Best For |
|---|---|---|---|
| AI Automation Pilot | 4 weeks | $2,497–$9,997 | SMB first-time buyers |
| AI SaaS Stack | 8 weeks | $14,997–$49,997 | SaaS companies |
| Content AI Agency | 6 weeks | $7,997–$29,997 | Marketing agencies |
| Workflow Automation | 6 weeks | $5,997–$24,997 | Operations-heavy businesses |
| AI Customer Support | 5 weeks | $3,997–$19,997 | E-commerce & support teams |

## Pricing

- **Standalone**: $14 — One product, one purchase
- **Bundle**: $37 — AI Revenue Toolkit (10+ products, 36% off)
- **Agency**: $97 — White-label & resell rights

## Deployment

This is the GitHub Pages deployment of the AI Agency Proposal Generator.
Live at: https://tennie321.github.io/ai-agency-proposal-generator/
