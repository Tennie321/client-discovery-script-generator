#!/usr/bin/env python3
"""
AI Client Discovery Script Generator v1.0
Generate customized discovery call scripts for AI automation prospects.
Zero dependencies — uses only the Python standard library.

Usage:
  python3 discovery_script_generator.py          # Interactive mode
  python3 discovery_script_generator.py --json input.json   # Batch mode
  python3 discovery_script_generator.py --list-industries   # Show supported industries
"""

import json
import sys
import os
from datetime import datetime

PRODUCT_NAME = "AI Client Discovery Script Generator"
VERSION = "1.0"
STANDALONE_PRICE = 14
BUNDLE_PRICE = 37

# ── Industry Data ──

INDUSTRIES = {
    "real_estate": {
        "name": "Real Estate",
        "pain_points": [
            "manual lead follow-up response times > 24 hours",
            "spending 15+ hours/week on listing data entry",
            "missed appointment confirmations and no-shows",
            "fragmented CRM data across MLS, showing apps, and spreadsheets",
            "slow contract-to-close document processing"
        ],
        "automation_opportunities": [
            "AI lead response agent (instant reply + qualification)",
            "automated listing syndication across 30+ portals",
            "smart scheduling with auto-reminders and time zone detection",
            "document extraction from contracts, disclosures, and addenda",
            "CRM enrichment from MLS, public records, and social signals"
        ],
        "roi_metrics": [
            "Lead response time: 24h -> 2 min (97% improvement)",
            "Admin hours: 20h/wk -> 3h/wk (85% reduction)",
            "Showings per agent: 8/mo -> 22/mo (175% increase)",
            "Conversion rate: 2.1% -> 5.8% on qualified leads"
        ],
        "decision_makers": ["Owner/Broker", "Operations Manager", "Lead Agent"],
        "questions": [
            "What's your current lead response time from inquiry to first contact?",
            "How many hours per week does your team spend on data entry across MLS, CRM, and showing tools?",
            "What percentage of scheduled showings end up as no-shows or double-bookings?",
            "Are you manually updating listing status across Zillow, Realtor.com, Redfin, and your website?",
            "How long does it take to process a contract from mutual acceptance to close?"
        ]
    },
    "healthcare": {
        "name": "Healthcare / Medical",
        "pain_points": [
            "patient no-show rates of 20-30% costing thousands per month",
            "manual insurance verification taking 10+ minutes per patient",
            "charting and note-taking consuming 40%+ of provider time",
            "appointment scheduling bottlenecks and phone tag with patients",
            "HIPAA-compliant document management inefficiencies"
        ],
        "automation_opportunities": [
            "AI appointment reminder system with intelligent rescheduling",
            "automated insurance eligibility verification workflow",
            "AI medical scribe for real-time charting during visits",
            "patient intake automation with pre-visit form processing",
            "claims coding assistance from clinical notes"
        ],
        "roi_metrics": [
            "No-show rate: 22% -> 4% (82% reduction, $12K saved/mo per 10 providers)",
            "Insurance verification: 12 min -> 45 sec (94% faster)",
            "Charting time: 2.5h/day -> 25 min/day (83% reduction per provider)",
            "Patient capacity: 18/day -> 26/day (44% increase per provider)"
        ],
        "decision_makers": ["Practice Administrator", "Medical Director", "Office Manager"],
        "questions": [
            "What's your current patient no-show rate and how much annual revenue does it represent?",
            "How much time do your providers spend on charting outside of patient hours daily?",
            "Are you still manually checking insurance eligibility via phone or payer portals?",
            "How many staff hours go into appointment scheduling and rescheduling each week?"
        ]
    },
    "ecommerce": {
        "name": "E-Commerce / Retail",
        "pain_points": [
            "customer support tickets piling up - 60%+ are repetitive questions",
            "manual order processing errors causing chargebacks and returns",
            "inventory management across multiple channels causing stockouts",
            "abandoned cart rate of 70%+ with no effective recovery sequence",
            "product listing optimization across marketplaces takes 20+ hours/week"
        ],
        "automation_opportunities": [
            "AI customer support agent (handles 80% of tickets autonomously)",
            "automated order routing and exception handling workflow",
            "cross-channel inventory sync with reorder point alerts",
            "personalized abandoned cart recovery with AI product recommendations",
            "automated product listing generator with SEO-optimized descriptions"
        ],
        "roi_metrics": [
            "Support tickets fully automated: 60%+ without human touch (saves $4,500/mo per 1,000 tickets)",
            "Order processing errors: 3.2% -> 0.3% (91% reduction)",
            "Cart recovery rate: 8% -> 24% (3x improvement, +$38K/mo per $1M GMV)",
            "Inventory stockout incidents: 12/mo -> 1/mo (92% reduction)"
        ],
        "decision_makers": ["CEO/Founder", "E-Commerce Manager", "Operations Director"],
        "questions": [
            "How many customer support tickets do you receive monthly, and what percentage are repetitive?",
            "What's your current abandoned cart rate and what recovery sequence do you have?",
            "How many channels do you sell on and how do you sync inventory between them?",
            "How much time does your team spend on listing optimization per week?",
            "What's your average order processing time from checkout to fulfillment?"
        ]
    },
    "professional_services": {
        "name": "Professional Services (Legal, Accounting, Consulting)",
        "pain_points": [
            "billable hour leakage from admin tasks eating 30%+ of work day",
            "document review and contract analysis taking hours per document",
            "client intake and qualification scattered across email, phone, and forms",
            "invoice generation and follow-up consuming partner time",
            "compliance documentation and reporting manual overhead"
        ],
        "automation_opportunities": [
            "AI document summarization and clause extraction engine",
            "automated client intake with intelligent qualification scoring",
            "smart invoice generation with auto-follow-up dunning",
            "AI meeting assistant that generates minutes, action items, and billing entries",
            "regulatory compliance monitoring and alert system"
        ],
        "roi_metrics": [
            "Billable hours reclaimed: 6h/wk per professional (30% increase)",
            "Document review time: 45 min -> 5 min (89% faster)",
            "Invoice-to-payment cycle: 45 days -> 12 days (73% reduction)",
            "Client intake to engagement letter: 5 days -> 4 hours (92% faster)"
        ],
        "decision_makers": ["Managing Partner", "Practice Manager", "Operations Director"],
        "questions": [
            "What percentage of your professionals' time is spent on non-billable admin tasks?",
            "How many documents does your firm review weekly and what's the average time per document?",
            "What does your current client intake process look like from inquiry to engagement letter?",
            "How are invoices currently generated and what's your average days outstanding?"
        ]
    },
    "manufacturing": {
        "name": "Manufacturing / Logistics",
        "pain_points": [
            "supply chain disruptions detected days after they happen",
            "manual quality inspection missing 15%+ of defects",
            "production scheduling conflicts causing 20%+ downtime",
            "inventory inaccuracies across warehouses and production lines",
            "safety compliance documentation backlog"
        ],
        "automation_opportunities": [
            "AI supply chain monitoring with predictive disruption alerts",
            "computer vision quality inspection on production line",
            "AI production scheduler optimizing machine utilization",
            "real-time inventory tracking with auto-replenishment triggers",
            "automated safety compliance documentation and audit trail"
        ],
        "roi_metrics": [
            "Supply disruption response: 48h -> 15 min (99.5% faster)",
            "Defect detection: 15% missed -> 99.8% caught (22% reduction in returns)",
            "Machine utilization: 63% -> 89% (41% increase, +$2.4M/yr per plant)",
            "Inventory accuracy: 78% -> 99.3% (working capital reduction of $800K)"
        ],
        "decision_makers": ["Plant Manager", "VP of Operations", "Supply Chain Director"],
        "questions": [
            "How do you currently detect supply chain disruptions and what's your typical response time?",
            "What are your current quality inspection methods and what's your defect escape rate?",
            "What is your current machine utilization rate and what causes most downtime?",
            "How accurate is your inventory tracking across facilities?"
        ]
    },
    "saas": {
        "name": "SaaS / Technology",
        "pain_points": [
            "customer onboarding taking 2-4 weeks with high churn in first 30 days",
            "support team overwhelmed by tier-1 questions that could be automated",
            "manual data migration and import processes requiring engineering time",
            "user feedback scattered across Intercom, email, NPS, and app reviews",
            "internal reporting and analytics requiring SQL skills to access"
        ],
        "automation_opportunities": [
            "AI onboarding assistant that guides users to first value in under 10 minutes",
            "AI customer support agent integrated into product with escalation routing",
            "automated data import/migration wizard with error detection",
            "unified feedback aggregator with sentiment analysis and trend detection",
            "natural language query interface for business analytics"
        ],
        "roi_metrics": [
            "Time-to-first-value: 21 days -> 6 days (71% reduction)",
            "Tier-1 support automated: 65% without human touch (saves $15K/mo at 500 tickets)",
            "Migration time: 3 days -> 2 hours (92% faster for standard imports)",
            "Time to insight from user feedback: 14 days -> real-time dashboard"
        ],
        "decision_makers": ["CEO/CTO", "Customer Success Director", "VP of Product"],
        "questions": [
            "What's your current average time-to-value for new customers and what's your 30-day churn rate?",
            "How many support tickets do you receive monthly and what percentage are tier-1 (could be automated)?",
            "What does your current onboarding process look like and where do customers typically get stuck?",
            "How are you currently collecting and acting on user feedback?"
        ]
    },
    "hospitality": {
        "name": "Hospitality / Travel",
        "pain_points": [
            "phone reservations overwhelming front desk during peak hours",
            "guest communications scattered across calls, email, SMS, and OTA messages",
            "dynamic pricing across OTAs causing rate parity violations",
            "manual check-in processes creating lobby bottlenecks on arrival days",
            "online review monitoring and response taking hours daily"
        ],
        "automation_opportunities": [
            "AI voice agent handling reservations and guest inquiries 24/7",
            "unified guest communication hub across all channels",
            "automated rate parity monitoring with instant adjustment alerts",
            "self-service check-in kiosk with room selection and upsells",
            "AI review response generator with sentiment-appropriate replies"
        ],
        "roi_metrics": [
            "Reservation capacity: handled via phone -> 3x capacity with AI voice agent",
            "Front desk check-in time: 8 min -> 1.5 min (81% faster)",
            "Rate parity violations detected: 2% breach rate -> 0.1% (95% reduction)",
            "Review response time: 48h -> under 15 min (99.5% faster)"
        ],
        "decision_makers": ["General Manager", "Director of Operations", "Revenue Manager"],
        "questions": [
            "How many calls does your front desk handle daily and how many go to voicemail?",
            "What's your current check-in process from arrival to room key?",
            "How are you currently managing rate parity across Booking.com, Expedia, and direct?",
            "How much time does your team spend daily on review monitoring and responses?"
        ]
    },
    "education": {
        "name": "Education / EdTech",
        "pain_points": [
            "grading and assessment feedback taking 15+ hours per instructor per week",
            "student support inquiries flooding email and LMS during enrollment periods",
            "manual enrollment processing with data entry errors in 8%+ of records",
            "curriculum content updates requiring significant instructor time",
            "student progress tracking siloed across LMS, spreadsheets, and email"
        ],
        "automation_opportunities": [
            "AI grading assistant for essays, code, and short-answer responses",
            "AI student support agent handling enrollment, scheduling, and FAQs",
            "automated enrollment workflow with document verification",
            "AI content generator for lesson plans, quizzes, and study guides",
            "student 360-degree dashboard aggregating progress across all systems"
        ],
        "roi_metrics": [
            "Grading time: 15h/wk -> 1.5h/wk per instructor (90% reduction)",
            "Student support response: 24h -> instant chatbot handling 70% of inquiries",
            "Enrollment errors: 8% -> 0.3% (96% reduction)",
            "Curriculum update cycle: 4 weeks -> 3 days (90% faster)"
        ],
        "decision_makers": ["Dean / Academic Director", "Registrar", "Director of Online Learning"],
        "questions": [
            "How many students are currently enrolled and what's your instructor-to-student ratio?",
            "What's your current grading workflow and how many hours per week does it consume per instructor?",
            "How do students currently get support for enrollment, scheduling, and course questions?",
            "How long does it take to update curriculum content when standards change?"
        ]
    },
    "construction": {
        "name": "Construction / Contracting",
        "pain_points": [
            "project documentation scattered across email, photos, and paper forms",
            "change order processing creating 2-3 week delays and disputes",
            "subcontractor coordination via phone, text, and spreadsheets",
            "material procurement timing mismatches causing site delays",
            "safety inspection documentation and compliance tracking manual overhead"
        ],
        "automation_opportunities": [
            "AI project document hub with auto-categorization of photos, RFIs, and submittals",
            "automated change order workflow with approval routing and cost impact analysis",
            "subcontractor communication and scheduling coordination platform",
            "AI material demand forecasting based on project schedule",
            "automated safety inspection checklist with photo evidence and sign-offs"
        ],
        "roi_metrics": [
            "Document retrieval time: 4h search -> 45 sec (99.7% faster)",
            "Change order cycle: 14 days -> 2 days (86% faster, saves 3.2% in dispute costs)",
            "Subcontractor scheduling conflicts: 8/mo -> 0.5/mo (94% reduction)",
            "Material delays: 15% of projects -> 2% (87% reduction)"
        ],
        "decision_makers": ["Project Manager", "Owner/Principal", "Construction Superintendent"],
        "questions": [
            "How do you currently manage project documents across your active job sites?",
            "What's your typical change order turnaround and how much revenue leakage does delay cause?",
            "How many subcontractors do you coordinate per project and what's your primary communication method?",
            "How often do material delivery timing issues cause crew downtime on site?"
        ]
    },
    "nonprofit": {
        "name": "Nonprofit / Association",
        "pain_points": [
            "donor data scattered across spreadsheets, email lists, and multiple CRMs",
            "grant application writing consuming 200+ hours per major submission",
            "volunteer scheduling and communication via manual email chains",
            "event registration and follow-up requiring dedicated staff",
            "impact reporting across programs inconsistent and time-consuming"
        ],
        "automation_opportunities": [
            "AI donor data unification and enrichment from all sources",
            "AI grant writing assistant with template generation and compliance checks",
            "volunteer management system with auto-scheduling and shift reminders",
            "AI event assistant handling registration, check-in, and post-event follow-up",
            "automated impact report generator from program data feeds"
        ],
        "roi_metrics": [
            "Donor data accuracy: 62% -> 98% (donation attribution improved by $180K/yr)",
            "Grant writing time: 200h -> 25h per submission (87% faster, 3x more grants submitted)",
            "Volunteer no-show rate: 25% -> 6% (76% reduction)",
            "Event planning admin time: 40h -> 6h per event (85% reduction)"
        ],
        "decision_makers": ["Executive Director", "Development Director", "Operations Manager"],
        "questions": [
            "What CRM or donor management system are you currently using and what's your data quality like?",
            "How many grants does your organization submit annually and how many hours per submission?",
            "How do you currently manage volunteers from recruitment through scheduling to recognition?",
            "What's your current event planning workflow and how much staff time goes into each event?"
        ]
    }
}

DISCOVERY_FRAMEWORK = {
    "name": "D.I.S.C.O.V.E.R.",
    "steps": [
        {"letter": "D", "word": "Diagnose", "description": "Current state"},
        {"letter": "I", "word": "Identify", "description": "Pain points"},
        {"letter": "S", "word": "Scope", "description": "Volume and cost"},
        {"letter": "C", "word": "Calculate", "description": "ROI projection"},
        {"letter": "O", "word": "Offer", "description": "Solution framing"},
        {"letter": "V", "word": "Validate", "description": "Objection handling"},
        {"letter": "E", "word": "Engage", "description": "Next steps"},
        {"letter": "R", "word": "Referrals", "description": "Network expansion"}
    ]
}

SCRIPT_TEMPLATE = """# DISCOVERY CALL SCRIPT -- {industry_name}
## Generated: {date}
## Framework: {framework_name}
## Prospect: {prospect_name} | {prospect_role} | {prospect_company}

---

## OPENING (2 min)
Goal: Establish rapport, set agenda, get buy-in for the process

{opener}

---

## PHASE 1: DIAGNOSE -- Current State (3 min)
Goal: Understand what they're doing now without judgment

### Key Questions:
1. {q1}
2. {q2}
3. How long has this been your current process?
4. Who else is involved in this workflow?

---

## PHASE 2: IDENTIFY -- Pain Points (4 min)
Goal: Surface emotional and financial cost of current process

### Key Questions:
1. {q3}
2. What happens when something goes wrong in this process?
3. If you could wave a magic wand and fix ONE thing about this, what would it be?

### Relevant Pain Points for {industry_name}:
{pain_points_bullets}

---

## PHASE 3: SCOPE -- Volume and Cost (4 min)
Goal: Quantify the problem in dollars and hours

### Key Questions:
1. How many times per week/day does this issue occur?
2. How many people are involved in handling it?
3. What would you estimate this costs your {org_type} per month in:
   - Direct labor hours?
   - Lost revenue/opportunity?
   - Error correction or rework?

---

## PHASE 4: CALCULATE -- ROI Projection (3 min)
Goal: Paint the after-picture with numbers

### {industry_name} Benchmarks:
{roi_metrics_bullets}

> "For a {org_type} your size, we have seen automation reduce this cost by 70-90%. Based on what you have shared, that is roughly ${estimated_savings}/month in direct savings -- plus the team time freed up for higher-value work."

---

## PHASE 5: OFFER -- Solution Framing (3 min)
Goal: Present the automation solution

### Relevant Automation Opportunities for {industry_name}:
{auto_opps_bullets}

### Suggested Approach:
{solution_pitch}

---

## PHASE 6: VALIDATE -- Objections (3 min)
Goal: Handle concerns and confirm fit

### Common Objections and Responses:

| Objection | Response |
|-----------|----------|
| "We have tried automation before and it didn't work" | "That is exactly why I start with discovery -- we only build what fits your workflow, not force a template." |
| "We don't have the budget right now" | "Let me show you the ROI math: if this saves you ${estimated_savings}/mo, it pays for itself in under 60 days." |
| "I am worried about implementation disruption" | "We roll this out in phases -- first step is a 2-week pilot on one workflow. If it doesn't deliver, no commitment." |
| "We are not technical enough to manage this" | "That is the point -- you don't touch the tech. We manage it end-to-end. You just use the results." |

---

## PHASE 7: ENGAGE -- Next Steps (2 min)
Goal: Clear commitment on next action

### Closing Script:
> {closing}

### Action Items:
- [ ] Schedule follow-up demo/call: _______________
- [ ] Send ROI summary PDF to prospect
- [ ] Identify 2-3 specific workflows for pilot
- [ ] Set pilot start date: _______________

---

## PHASE 8: REFERRALS -- Network Expansion (1 min)
Goal: Leverage satisfied prospect into pipeline expansion

{referral_script}

---

## BONUS: Industry-Specific Trigger Events
Watch for these -- they signal urgent buying intent:
{trigger_events}

---

*Generated by {product_name} v{version}*
*{date}*
"""


def get_industry(industry_key):
    return INDUSTRIES.get(industry_key)


def list_industries():
    print(f"\n{'=' * 60}")
    print(f"  {PRODUCT_NAME} v{VERSION}")
    print(f"{'=' * 60}")
    print(f"\n  Supported Industries ({len(INDUSTRIES)}):")
    print(f"  {'-' * 56}")
    for key, data in sorted(INDUSTRIES.items()):
        print(f"  {key:25s} -> {data['name']}")
    print()


def interactive_mode():
    print(f"\n{'=' * 60}")
    print(f"  {PRODUCT_NAME} v{VERSION}")
    print(f"  Generate a tailored discovery call script")
    print(f"{'=' * 60}\n")

    print("-- Prospect Information --")
    prospect_name = input("  Prospect name: ").strip() or "Your Prospect"
    prospect_role = input("  Prospect role/title: ").strip() or "Decision Maker"
    prospect_company = input("  Company name: ").strip() or "Their Company"
    prospect_industry_raw = input("  Industry (type '?' to see list): ").strip().lower()

    if prospect_industry_raw == "?":
        list_industries()
        prospect_industry_raw = input("  Industry: ").strip().lower()

    industry = None
    if prospect_industry_raw in INDUSTRIES:
        industry = INDUSTRIES[prospect_industry_raw]
    else:
        matches = [k for k in INDUSTRIES if prospect_industry_raw in k or prospect_industry_raw in INDUSTRIES[k]["name"].lower()]
        if matches:
            industry = INDUSTRIES[matches[0]]
            print(f"  -> Matched to: {INDUSTRIES[matches[0]]['name']}")
        else:
            print(f"  -> Industry '{prospect_industry_raw}' not found. Using generic.")
            industry = {
                "name": prospect_industry_raw.title(),
                "pain_points": ["manual processes that waste time and money"],
                "automation_opportunities": ["AI workflow automation"],
                "roi_metrics": ["Process efficiency: 60-80% improvement", "Manual hours: reduced by 70%+"],
                "decision_makers": ["Decision Maker"],
                "questions": [
                    "What is the most time-consuming manual process in your department?",
                    "How many hours per week does your team spend on repetitive tasks?",
                    "What would you do with an extra 10 hours per week?"
                ]
            }

    print(f"\n-- Pain Focus (for {industry['name']}) --")
    print(f"  Common pain points:")
    for i, pp in enumerate(industry["pain_points"], 1):
        print(f"    {i}. {pp}")
    pain_choice = input(f"  Pick 1-{len(industry['pain_points'])} or describe your own: ").strip()
    if pain_choice.isdigit() and 1 <= int(pain_choice) <= len(industry["pain_points"]):
        pain_focus = industry["pain_points"][int(pain_choice) - 1]
    else:
        pain_focus = pain_choice or industry["pain_points"][0]

    possible_types = {
        "real_estate": "real estate firm",
        "healthcare": "medical practice",
        "ecommerce": "e-commerce business",
        "professional_services": "professional services firm",
        "manufacturing": "manufacturing facility",
        "saas": "SaaS company",
        "hospitality": "hospitality business",
        "education": "educational institution",
        "construction": "construction firm",
        "nonprofit": "nonprofit organization"
    }
    org_type = possible_types.get(prospect_industry_raw, "business")

    print(f"\n-- Cost Estimation --")
    hours_wasted = input("  Approximate hours/week wasted on the problem: ").strip()
    hours_wasted = int(hours_wasted) if hours_wasted.isdigit() else 20
    hourly_rate = input("  Average hourly cost (including burden) [$]: ").strip()
    hourly_rate = int(hourly_rate) if hourly_rate.isdigit() else 50
    monthly_savings = int(hours_wasted * hourly_rate * 4 * 0.75)
    estimated_savings = f"{monthly_savings:,}"

    openers = {
        "real_estate": ("%s, I have been studying how top real estate teams are handling %s. "
                        "Most are spending 15+ hours a week on it and the ones using AI have cut that "
                        "to under 2 hours while growing their pipeline by 40 percent. "
                        "I would love to share what I am seeing.") % (prospect_name, pain_focus),
        "healthcare": ("%s, I work with medical practices that were spending %d+ hours/week on %s. "
                       "Now they have cut that to under 30 minutes while reducing no-shows by 80 percent. "
                       "I think there is something relevant for your team.") % (prospect_name, hours_wasted, pain_focus),
        "ecommerce": ("%s, I have been analyzing how e-commerce brands handle %s, and there is a "
                      "massive gap between the top performers and everyone else. The ones using automation "
                      "are converting %dh/week of manual work into revenue. Want to see how?"
                      ) % (prospect_name, pain_focus, hours_wasted),
        "saas": ("%s, I help SaaS companies eliminate %s bottlenecks. One client cut their onboarding "
                 "time from 21 days to 6 days just by automating %s. I think you could see similar results."
                 ) % (prospect_name, pain_focus, pain_focus),
        "professional_services": ("%s, I noticed most professional services firms lose 30 percent of their "
                                   "billable capacity to %s. I have built systems that flip that, reclaiming "
                                   "30 percent+ without adding headcount. Worth exploring?"
                                   ) % (prospect_name, pain_focus),
        "manufacturing": ("%s, I have been working with manufacturing facilities on %s and seeing 90 percent+ "
                          "reduction in manual effort while improving accuracy. Given your operation, "
                          "I think there is a significant opportunity here.") % (prospect_name, pain_focus),
        "hospitality": ("%s, I help hospitality businesses automate %s so their team can focus on guests "
                        "instead of admin work. One property cut response time from hours to seconds. "
                        "Sound interesting?") % (prospect_name, pain_focus),
        "education": ("%s, I work with educational institutions on automating %s. One dean office "
                      "reclaimed %d+ hours per week of staff time. I would love to explore what that "
                      "looks like for you.") % (prospect_name, pain_focus, hours_wasted),
        "construction": ("%s, I have been helping construction firms eliminate the %s bottleneck that "
                         "causes most of their project delays. One PM cut documentation time by 90 percent "
                         "and reduced RFI disputes by 75 percent. Let me show you how."
                         ) % (prospect_name, pain_focus),
        "nonprofit": ("%s, I help nonprofits redirect more of their budget to mission by automating %s. "
                      "One org saved %dh/week of staff time, the equivalent of a free part-time hire. "
                      "I would love to explore this for your team.") % (prospect_name, pain_focus, hours_wasted),
    }
    opener = openers.get(prospect_industry_raw,
                         ("%s, I help businesses eliminate the manual overhead of %s. Based on what "
                          "I have seen with similar organizations, there is a significant efficiency gain "
                          "available, likely saving $%s+ monthly. Would exploring that be valuable?"
                          ) % (prospect_name, pain_focus, estimated_savings))

    main_opp = industry["automation_opportunities"][0] if industry["automation_opportunities"] else "AI workflow automation"
    solution_pitch = ("Based on your situation, I recommend starting with %s. This alone would save you "
                      "an estimated $%s/month while freeing up %dh/week of your team time. "
                      "We would pilot it in 2 weeks. If it delivers the projected ROI, we expand from there."
                      ) % (main_opp, estimated_savings, hours_wasted)

    closing = ("%s, here is what I am hearing: you are spending %dh/week on %s, costing roughly "
               "$%s/month. I have a solution that can cut that by 75 percent+ in under 2 weeks. "
               "Let us set up a 30-minute demo where I show you exactly how it would work for your team. "
               "Does next Tuesday or Thursday work for you?"
               ) % (prospect_name, hours_wasted, pain_focus, estimated_savings)

    referral_script = (
        'Before we wrap up, who else in your organization deals with %s? '
        'Or is there another department head who would benefit from this kind of efficiency gain? '
        'I am not asking for an intro now, just curious about where else this could make an impact.'
    ) % pain_focus

    trigger_sets = {
        "real_estate": [
            "New brokerage/team launched or expanded",
            "CRM migration or new tech stack investment",
            "Hiring spike (new agents joining team)",
            "Competitor adopting AI and winning listings"
        ],
        "healthcare": [
            "EHR system upgrade or migration",
            "New office location or expanded practice",
            "Staff complaints about charting/admin burden",
            "Penalty from payer for documentation errors"
        ],
        "ecommerce": [
            "New marketplace launch (Amazon, Walmart, TikTok Shop)",
            "Black Friday / Cyber Monday post-mortem",
            "Customer satisfaction scores declining",
            "Investor pressure on unit economics"
        ],
        "saas": [
            "Series A/B funding round (scaling support)",
            "New product launch with onboarding surge",
            "Churn spike in first 30 days",
            "Support team headcount freeze/hiring cap"
        ],
        "professional_services": [
            "New practice area or office opening",
            "Client audit revealing documentation gaps",
            "Recruiting struggle for admin/paralegal roles",
            "Insurance carrier demanding digital workflows"
        ],
        "manufacturing": [
            "New production line or facility opening",
            "Quality audit failure",
            "Major customer requiring digital compliance",
            "Labor shortage affecting production targets"
        ],
        "hospitality": [
            "Seasonal hiring surge for summer/holidays",
            "OTA rating drop below 4.0",
            "New property management system deployment",
            "Competitor property using self-check-in tech"
        ],
        "education": [
            "New semester enrollment surge",
            "Accreditation review cycle approaching",
            "LMS platform migration",
            "Faculty complaints about grading workload"
        ],
        "construction": [
            "New project > $10M breaking ground",
            "Previous project had cost overrun > 15%",
            "Safety violation citation",
            "Subcontractor dispute that delayed project"
        ],
        "nonprofit": [
            "Major donor asking for impact metrics",
            "Grant deadline cluster (3+ submissions in 30 days)",
            "Volunteer coordinator turnover",
            "Annual report deadline approaching"
        ]
    }
    trigger_events = "\n".join(["  - " + t for t in trigger_sets.get(prospect_industry_raw, [
        "New system investment or migration",
        "Staffing shortages or hiring freeze",
        "Competitor adopting automation",
        "Regulatory or compliance deadline approaching"
    ])])

    script = SCRIPT_TEMPLATE.format(
        industry_name=industry["name"],
        date=datetime.now().strftime("%B %d, %Y"),
        framework_name=DISCOVERY_FRAMEWORK["name"],
        prospect_name=prospect_name,
        prospect_role=prospect_role,
        prospect_company=prospect_company,
        opener=opener,
        pain_focus=pain_focus,
        q1=industry["questions"][0] if industry["questions"] else "What is your current process?",
        q2=industry["questions"][1] if len(industry["questions"]) > 1 else "What challenges do you face?",
        q3=industry["questions"][2] if len(industry["questions"]) > 2 else "What is the biggest frustration?",
        pain_points_bullets="\n".join(["  - " + pp for pp in industry["pain_points"]]),
        roi_metrics_bullets="\n".join(["  - " + rm for rm in industry["roi_metrics"]]),
        auto_opps_bullets="\n".join(["  - " + ao for ao in industry["automation_opportunities"]]),
        estimated_savings=estimated_savings,
        org_type=org_type,
        solution_pitch=solution_pitch,
        closing=closing,
        referral_script=referral_script,
        trigger_events=trigger_events,
        product_name=PRODUCT_NAME,
        version=VERSION
    )

    safe_company = prospect_company.lower().replace(" ", "_").replace("/", "_")
    filename = f"discovery_script_{safe_company}_{datetime.now().strftime('%Y%m%d')}.md"
    filepath = filename

    with open(filepath, "w") as f:
        f.write(script)

    print(f"\n{'=' * 60}")
    print(f"  Script Saved: {filepath}")
    print(f"  {len(script)} characters -- {len(script.splitlines())} lines")
    print(f"{'=' * 60}")
    print()
    print(script)

    return filepath


def batch_mode(json_path):
    try:
        with open(json_path, "r") as f:
            data = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError) as e:
        print(f"Error loading {json_path}: {e}")
        sys.exit(1)

    prospects = data if isinstance(data, list) else [data]
    generated = []

    for i, prospect in enumerate(prospects):
        print(f"\nProcessing prospect {i+1}/{len(prospects)}: {prospect.get('company', 'Unknown')}")
        industry_key = prospect.get("industry", "").lower().replace(" ", "_")
        industry_data = get_industry(industry_key)
        if not industry_data:
            matches = [k for k in INDUSTRIES if industry_key in k or industry_key in INDUSTRIES[k]["name"].lower()]
            if matches:
                industry_data = INDUSTRIES[matches[0]]
            else:
                industry_data = {
                    "name": industry_key.title(),
                    "pain_points": ["manual processes wasting time and money"],
                    "automation_opportunities": ["AI workflow automation"],
                    "roi_metrics": ["Process efficiency: 60-80% improvement"],
                    "decision_makers": ["Decision Maker"],
                    "questions": ["What is your most time-consuming manual process?"]
                }

        hours_wasted = prospect.get("hours_wasted_weekly", 20)
        hourly_rate = prospect.get("hourly_cost", 50)
        pain_focus = prospect.get("pain_focus", industry_data["pain_points"][0])
        estimated_savings = f"{int(hours_wasted * hourly_rate * 4 * 0.75):,}"

        script = ("# DISCOVERY CALL SCRIPT -- %s\n"
                  "## Generated: %s\n"
                  "## Framework: D.I.S.C.O.V.E.R.\n"
                  "## Prospect: %s | %s | %s\n\n---\n\n"
                  "## Pain Focus: %s\n"
                  "## Estimated Monthly Savings: $%s\n\n"
                  "### Industry: %s\n"
                  "### Relevant Pain Points:\n%s\n\n"
                  "### Automation Opportunities:\n%s\n\n"
                  "### ROI Benchmarks:\n%s\n\n"
                  "### Discovery Questions:\n%s\n\n---\n\n"
                  "*Generated by %s v%s*\n"
                  ) % (
                      industry_data["name"],
                      datetime.now().strftime("%B %d, %Y"),
                      prospect.get("name", "Prospect"),
                      prospect.get("role", "Decision Maker"),
                      prospect.get("company", "Company"),
                      pain_focus,
                      estimated_savings,
                      industry_data["name"],
                      "\n".join(["  - " + pp for pp in industry_data["pain_points"]]),
                      "\n".join(["  - " + ao for ao in industry_data["automation_opportunities"]]),
                      "\n".join(["  - " + rm for rm in industry_data["roi_metrics"]]),
                      "\n".join(["%d. %s" % (j+1, q) for j, q in enumerate(industry_data["questions"])]),
                      PRODUCT_NAME, VERSION
                  )

        safe_company = prospect.get("company", prospect.get("name", f"prospect_{i}")).lower().replace(" ", "_")
        filename = f"discovery_script_{safe_company}_{datetime.now().strftime('%Y%m%d')}.md"
        with open(filename, "w") as f:
            f.write(script)
        generated.append(filename)
        print(f"  Saved: {filename}")

    print(f"\nGenerated {len(generated)} scripts successfully!")
    return generated


def main():
    if "--help" in sys.argv or "-h" in sys.argv:
        print(f"{PRODUCT_NAME} v{VERSION}")
        print()
        print("Usage:")
        print(f"  python3 {os.path.basename(__file__)}              Interactive mode")
        print(f"  python3 {os.path.basename(__file__)} --json file.json   Batch mode")
        print(f"  python3 {os.path.basename(__file__)} --list-industries  List supported industries")
        print(f"  python3 {os.path.basename(__file__)} --help            This message")
        print()
        print("JSON format:")
        print('[{"name": "Jane Smith", "role": "VP of Ops", "company": "Acme Corp", "industry": "manufacturing", "pain_focus": "quality inspection", "hours_wasted_weekly": 35, "hourly_cost": 65}]')
        return

    if "--list-industries" in sys.argv:
        list_industries()
        return

    if "--json" in sys.argv:
        idx = sys.argv.index("--json")
        if idx + 1 < len(sys.argv):
            batch_mode(sys.argv[idx + 1])
        else:
            print("Usage: --json <filepath>")
        return

    interactive_mode()


if __name__ == "__main__":
    main()