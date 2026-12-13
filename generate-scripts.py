#!/usr/bin/env python3
"""
Script Generator — Reads master-prospects.csv + script-templates.csv
Outputs: personalized-scripts.csv with one row per prospect, ready to copy-paste
"""
import csv
import sys
from pathlib import Path

PROSPECTS_FILE = Path("master-prospects.csv")
TEMPLATES_FILE = Path("script-templates.csv")
OUTPUT_FILE = Path("personalized-scripts.csv")

def load_prospects():
    prospects = []
    with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Skip empty rows
            if row.get('Business Name', '').strip():
                prospects.append(row)
    return prospects

def load_templates():
    templates = {}
    with open(TEMPLATES_FILE, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cat = row['Category']
            plat = row['Platform']
            lang = row['Language']
            key = (cat, plat, lang)
            if key not in templates:
                templates[key] = []
            templates[key].append(row)
    return templates

def pick_template(templates, category, platform):
    """Pick best template for category+platform (prefer Hindi for WhatsApp India)"""
    candidates = []
    for (cat, plat, lang), tmpls in templates.items():
        if cat == category and plat == platform:
            candidates.extend(tmpls)
    if not candidates:
        return None
    # Prefer Hindi for WhatsApp India, English for Upwork/LinkedIn
    if platform == 'WhatsApp':
        hindi = [t for t in candidates if t['Language'] == 'Hindi']
        if hindi: return hindi[0]
        hinglish = [t for t in candidates if t['Language'] == 'Hinglish']
        if hinglish: return hinglish[0]
    if platform == 'Instagram DM':
        # Use English for IG
        english = [t for t in candidates if t['Language'] == 'English']
        if english: return english[0]
    return candidates[0]

def personalize(template, prospect):
    """Replace placeholders in template with prospect data"""
    replacements = {
        '{Name}': prospect.get('Owner/Contact Name', '').strip() or 'there',
        '{Business}': prospect.get('Business Name', '').strip() or 'your business',
        '{City}': prospect.get('City', '').strip() or 'your city',
        '{Phone}': prospect.get('Phone/WhatsApp', '').strip(),
        '{Email}': prospect.get('Email', '').strip(),
    }
    result = {}
    for key, value in template.items():
        if isinstance(value, str):
            for placeholder, repl in replacements.items():
                value = value.replace(placeholder, repl)
            result[key] = value
        else:
            result[key] = value
    return result

def main():
    if not PROSPECTS_FILE.exists():
        print(f"❌ {PROSPECTS_FILE} not found")
        sys.exit(1)
    if not TEMPLATES_FILE.exists():
        print(f"❌ {TEMPLATES_FILE} not found")
        sys.exit(1)

    prospects = load_prospects()
    templates = load_templates()

    print(f"Loaded {len(prospects)} prospects with data")
    print(f"Loaded {sum(len(v) for v in templates.values())} script templates")

    output_rows = []
    for p in prospects:
        cat = p.get('Category', '').strip()
        plat = p.get('Platform', '').strip()
        if not cat or not plat:
            continue

        template = pick_template(templates, cat, plat)
        if not template:
            print(f"WARNING: No template for {cat} / {plat} -- skipping {p.get('Business Name')}")
            continue

        script = personalize(template, p)
        output_rows.append({
            'Business Name': p.get('Business Name', ''),
            'Owner/Contact Name': p.get('Owner/Contact Name', ''),
            'Phone/WhatsApp': p.get('Phone/WhatsApp', ''),
            'Platform': plat,
            'Category': cat,
            'Script Name': script.get('Script Name', ''),
            'Subject Line': script.get('Subject Line', ''),
            'Message Body': script.get('Message Body', ''),
            'CTA': script.get('CTA', ''),
            'Price Mention': script.get('Price Mention', ''),
            'Follow-up 6h': script.get('Follow-up 6h', ''),
            'Follow-up 24h': script.get('Follow-up 24h', ''),
            'Language': script.get('Language', ''),
            'Status': 'READY TO SEND'
        })

    # Write output
    fieldnames = ['Business Name','Owner/Contact Name','Phone/WhatsApp','Platform','Category',
                  'Script Name','Subject Line','Message Body','CTA','Price Mention',
                  'Follow-up 6h','Follow-up 24h','Language','Status']
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(output_rows)

    print(f"Generated {len(output_rows)} personalized scripts -> {OUTPUT_FILE}")
    print("\nNext steps:")
    print("   1. Open personalized-scripts.csv in Excel/Google Sheets")
    print("   2. Each row = one ready-to-copy message")
    print("   3. Send -> update master-prospects.csv Status column")
    print("   4. Run this script again anytime you add new prospects")

if __name__ == '__main__':
    main()