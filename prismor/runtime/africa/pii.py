"""
African PII Detection Patterns for Prismor

Provides PII detection for African languages and regulatory identifiers
across 23 African countries and 13 African locales.
"""

import re
from typing import Dict, List, Pattern
from dataclasses import dataclass, field


@dataclass
class PIIPattern:
    """A PII detection pattern."""
    name: str
    pattern: Pattern
    category: str  # national_id, financial, contact, location, document
    country: str
    language: str = ""
    severity: str = "high"
    description: str = ""


# African National ID Patterns
AFRICAN_NATIONAL_IDS = [
    # Kenya
    PIIPattern(
        name="kenya_kra_pin",
        pattern=re.compile(r'\b[A-Z]\d{9}[A-Z]\b'),
        category="national_id",
        country="kenya",
        language="en",
        description="Kenya Revenue Authority PIN",
    ),
    PIIPattern(
        name="kenya_national_id",
        pattern=re.compile(r'\b\d{7,8}\b'),
        category="national_id",
        country="kenya",
        language="en",
        severity="medium",
        description="Kenya National ID (7-8 digits)",
    ),
    PIIPattern(
        name="kenya_huduma_number",
        pattern=re.compile(r'\b\d{10,12}\b'),
        category="national_id",
        country="kenya",
        language="en",
        description="Kenya Huduma Namba",
    ),
    
    # Nigeria
    PIIPattern(
        name="nigeria_bvn",
        pattern=re.compile(r'\b\d{11}\b'),
        category="national_id",
        country="nigeria",
        language="en",
        description="Bank Verification Number",
    ),
    PIIPattern(
        name="nigeria_nin",
        pattern=re.compile(r'\b\d{11}\b'),
        category="national_id",
        country="nigeria",
        language="en",
        description="National Identification Number",
    ),
    PIIPattern(
        name="nigeria_voters_card",
        pattern=re.compile(r'\b[A-Z]{3}\d{7,10}\b'),
        category="national_id",
        country="nigeria",
        language="en",
        severity="medium",
        description="Nigeria Voter's Card",
    ),
    
    # Ghana
    PIIPattern(
        name="ghana_card",
        pattern=re.compile(r'\b\d{15}\b'),
        category="national_id",
        country="ghana",
        language="en",
        description="Ghana Card (National ID)",
    ),
    PIIPattern(
        name="ghana_voters_id",
        pattern=re.compile(r'\b\d{10}\b'),
        category="national_id",
        country="ghana",
        language="en",
        severity="medium",
        description="Ghana Voter ID",
    ),
    
    # South Africa
    PIIPattern(
        name="south_africa_id",
        pattern=re.compile(r'\b\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{4}\b'),
        category="national_id",
        country="south_africa",
        language="en",
        description="South African ID Number (YYMMDDSSSSCAZ)",
    ),
    PIIPattern(
        name="south_africa_passport",
        pattern=re.compile(r'\b[A-Z]\d{8}\b'),
        category="national_id",
        country="south_africa",
        language="en",
        severity="medium",
        description="South African Passport",
    ),
    
    # Tanzania
    PIIPattern(
        name="tanzania_nida",
        pattern=re.compile(r'\b\d{20}\b'),
        category="national_id",
        country="tanzania",
        language="sw",
        description="Tanzania NIDA National ID",
    ),
    
    # Uganda
    PIIPattern(
        name="uganda_nin",
        pattern=re.compile(r'\b\d{14}\b'),
        category="national_id",
        country="uganda",
        language="en",
        description="Uganda National Identification Number",
    ),
    
    # Zambia
    PIIPattern(
        name="zambia_nrc",
        pattern=re.compile(r'\b\d{6}/\d{2}/\d{1}\b'),
        category="national_id",
        country="zambia",
        language="en",
        description="Zambia National Registration Card",
    ),
    
    # Zimbabwe
    PIIPattern(
        name="zimbabwe_id",
        pattern=re.compile(r'\b\d{2}-\d{6,7}[A-Z]\b'),
        category="national_id",
        country="zimbabwe",
        language="en",
        description="Zimbabwe National ID",
    ),
    
    # Rwanda
    PIIPattern(
        name="rwanda_national_id",
        pattern=re.compile(r'\b1\d{15}\b'),
        category="national_id",
        country="rwanda",
        language="rw",
        description="Rwanda National ID (16 digits starting with 1)",
    ),
    
    # Ethiopia
    PIIPattern(
        name="ethiopia_national_id",
        pattern=re.compile(r'\b\d{12}\b'),
        category="national_id",
        country="ethiopia",
        language="am",
        description="Ethiopia National ID (Fayda)",
    ),
    
    # Egypt
    PIIPattern(
        name="egypt_national_id",
        pattern=re.compile(r'\b\d{14}\b'),
        category="national_id",
        country="egypt",
        language="ar",
        description="Egypt National ID",
    ),
    
    # Morocco
    PIIPattern(
        name="morocco_cin",
        pattern=re.compile(r'\b[A-Z]{1,2}\d{5,6}\b'),
        category="national_id",
        country="morocco",
        language="ar",
        description="Morocco Carte d'Identité Nationale",
    ),
    
    # Senegal
    PIIPattern(
        name="senegal_national_id",
        pattern=re.compile(r'\b\d{13}\b'),
        category="national_id",
        country="senegal",
        language="fr",
        description="Senegal National ID",
    ),
    
    # Ivory Coast
    PIIPattern(
        name="ivory_coast_national_id",
        pattern=re.compile(r'\b\d{10}\b'),
        category="national_id",
        country="ivory_coast",
        language="fr",
        description="Ivory Coast National ID",
    ),
]

# African Financial Identifiers
AFRICAN_FINANCIAL_IDS = [
    # Mobile Money Numbers
    PIIPattern(
        name="mpesa_phone",
        pattern=re.compile(r'(?:\+254|0)(7\d{8})'),
        category="financial",
        country="kenya",
        language="en",
        description="M-Pesa phone number",
    ),
    PIIPattern(
        name="mtn_momo_ghana",
        pattern=re.compile(r'(?:\+233|0)(2[0-9]{8})'),
        category="financial",
        country="ghana",
        language="en",
        description="MTN MoMo Ghana number",
    ),
    PIIPattern(
        name="mtn_momo_nigeria",
        pattern=re.compile(r'(?:\+234|0)(7[0-9]{9})'),
        category="financial",
        country="nigeria",
        language="en",
        description="MTN MoMo Nigeria number",
    ),
    PIIPattern(
        name="airtel_money_kenya",
        pattern=re.compile(r'(?:\+254|0)(7\d{8})'),
        category="financial",
        country="kenya",
        language="en",
        description="Airtel Money Kenya",
    ),
    PIIPattern(
        name="airtel_money_uganda",
        pattern=re.compile(r'(?:\+256|0)(7\d{8})'),
        category="financial",
        country="uganda",
        language="en",
        description="Airtel Money Uganda",
    ),
    PIIPattern(
        name="orange_money_senegal",
        pattern=re.compile(r'(?:\+221|0)(7\d{8})'),
        category="financial",
        country="senegal",
        language="fr",
        description="Orange Money Senegal",
    ),
    PIIPattern(
        name="ecocash_zimbabwe",
        pattern=re.compile(r'(?:\+263|0)(7[1378]\d{7})'),
        category="financial",
        country="zimbabwe",
        language="en",
        description="EcoCash Zimbabwe",
    ),
    PIIPattern(
        name="paga_nigeria",
        pattern=re.compile(r'(?:\+234|0)(7\d{9}|8\d{9}|9\d{9})'),
        category="financial",
        country="nigeria",
        language="en",
        description="Paga Nigeria phone",
    ),
    PIIPattern(
        name="opay_nigeria",
        pattern=re.compile(r'(?:\+234|0)(7\d{9}|8\d{9}|9\d{9})'),
        category="financial",
        country="nigeria",
        language="en",
        description="OPay Nigeria phone",
    ),
    
    # Bank Account Patterns
    PIIPattern(
        name="nigeria_nuban",
        pattern=re.compile(r'\b\d{10}\b'),
        category="financial",
        country="nigeria",
        language="en",
        description="Nigeria NUBAN Account Number",
    ),
    PIIPattern(
        name="kenya_bank_account",
        pattern=re.compile(r'\b\d{10,16}\b'),
        category="financial",
        country="kenya",
        language="en",
        severity="medium",
        description="Kenya Bank Account",
    ),
    PIIPattern(
        name="ghana_bank_account",
        pattern=re.compile(r'\b\d{13}\b'),
        category="financial",
        country="ghana",
        language="en",
        description="Ghana Bank Account",
    ),
    PIIPattern(
        name="south_africa_bank_account",
        pattern=re.compile(r'\b\d{11}\b'),
        category="financial",
        country="south_africa",
        language="en",
        description="South Africa Bank Account",
    ),
    
    # SWIFT/BIC for African banks
    PIIPattern(
        name="african_swift",
        pattern=re.compile(r'\b[A-Z]{4}[A-Z]{2}[A-Z0-9]{2}([A-Z0-9]{3})?\b'),
        category="financial",
        country="africa",
        language="en",
        severity="medium",
        description="SWIFT/BIC Code (African banks)",
    ),
    
    # IBAN for African countries
    PIIPattern(
        name="african_iban",
        pattern=re.compile(r'\b[A-Z]{2}\d{2}[A-Z0-9]{10,30}\b'),
        category="financial",
        country="africa",
        language="en",
        severity="medium",
        description="IBAN (African countries: MU, SC, ZA, etc.)",
    ),
]

# African Contact Information
AFRICAN_CONTACT_PATTERNS = [
    # Phone numbers by country
    PIIPattern(
        name="kenya_phone",
        pattern=re.compile(r'(?:\+254|0)(1\d{8}|7\d{8})'),
        category="contact",
        country="kenya",
        language="en",
        description="Kenya phone number",
    ),
    PIIPattern(
        name="nigeria_phone",
        pattern=re.compile(r'(?:\+234|0)(7\d{9}|8\d{9}|9\d{9})'),
        category="contact",
        country="nigeria",
        language="en",
        description="Nigeria phone number",
    ),
    PIIPattern(
        name="ghana_phone",
        pattern=re.compile(r'(?:\+233|0)(2\d{8}|5\d{8})'),
        category="contact",
        country="ghana",
        language="en",
        description="Ghana phone number",
    ),
    PIIPattern(
        name="south_africa_phone",
        pattern=re.compile(r'(?:\+27|0)(6\d{8}|7\d{8}|8\d{8})'),
        category="contact",
        country="south_africa",
        language="en",
        description="South Africa phone number",
    ),
    PIIPattern(
        name="uganda_phone",
        pattern=re.compile(r'(?:\+256|0)(7\d{8})'),
        category="contact",
        country="uganda",
        language="en",
        description="Uganda phone number",
    ),
    PIIPattern(
        name="tanzania_phone",
        pattern=re.compile(r'(?:\+255|0)(6\d{8}|7\d{8})'),
        category="contact",
        country="tanzania",
        language="sw",
        description="Tanzania phone number",
    ),
    PIIPattern(
        name="rwanda_phone",
        pattern=re.compile(r'(?:\+250|0)(7\d{8})'),
        category="contact",
        country="rwanda",
        language="rw",
        description="Rwanda phone number",
    ),
    PIIPattern(
        name="ethiopia_phone",
        pattern=re.compile(r'(?:\+251|0)(9\d{8})'),
        category="contact",
        country="ethiopia",
        language="am",
        description="Ethiopia phone number",
    ),
    PIIPattern(
        name="egypt_phone",
        pattern=re.compile(r'(?:\+20|0)(1\d{9})'),
        category="contact",
        country="egypt",
        language="ar",
        description="Egypt phone number",
    ),
    
    # Email patterns (generic but with African TLDs)
    PIIPattern(
        name="african_email",
        pattern=re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.(co\.(ke|za|ng|gh|ug|tz|rw|et|eg|ma|sn|ci|zm|zw|mw|bw|na|sz|ls|km|mu|sc|st|cv|dj|er|so|sd|ss|td|cf|cg|cd|ga|gq|gw|lr|ml|mr|ne|sl|sn|tg|tn)\b'),
        category="contact",
        country="africa",
        language="en",
        severity="medium",
        description="Email with African ccTLD",
    ),
]

# African Address/Location Patterns
AFRICAN_LOCATION_PATTERNS = [
    # Postal codes
    PIIPattern(
        name="south_africa_postal",
        pattern=re.compile(r'\b\d{4}\b'),
        category="location",
        country="south_africa",
        language="en",
        severity="low",
        description="South Africa postal code",
    ),
    PIIPattern(
        name="kenya_postal",
        pattern=re.compile(r'\b\d{5}\b'),
        category="location",
        country="kenya",
        language="en",
        severity="low",
        description="Kenya postal code",
    ),
    PIIPattern(
        name="nigeria_postal",
        pattern=re.compile(r'\b\d{6}\b'),
        category="location",
        country="nigeria",
        language="en",
        severity="low",
        description="Nigeria postal code",
    ),
    PIIPattern(
        name="ghana_postal",
        pattern=re.compile(r'\b[A-Z]{2}-\d{3}-\d{4}\b'),
        category="location",
        country="ghana",
        language="en",
        description="Ghana digital address (e.g., GA-123-4567)",
    ),
]

# Combined all patterns
ALL_AFRICAN_PII_PATTERNS = (
    AFRICAN_NATIONAL_IDS +
    AFRICAN_FINANCIAL_IDS +
    AFRICAN_CONTACT_PATTERNS +
    AFRICAN_LOCATION_PATTERNS
)

# Language mapping for African locales
AFRICAN_LANGUAGES = {
    "en": ["kenya", "nigeria", "ghana", "south_africa", "uganda", "tanzania", "zambia", "zimbabwe", "rwanda", "malawi", "botswana", "namibia", "mauritius", "seychelles", "sierra_leone", "liberia", "gambia"],
    "sw": ["tanzania", "kenya", "uganda", "rwanda", "burundi", "drc"],
    "am": ["ethiopia"],
    "ha": ["nigeria", "niger", "ghana", "cameroon"],
    "yo": ["nigeria", "benin"],
    "zu": ["south_africa"],
    "xh": ["south_africa"],
    "af": ["south_africa", "namibia"],
    "ar": ["egypt", "morocco", "algeria", "tunisia", "libya", "sudan", "mauritania"],
    "fr": ["senegal", "ivory_coast", "cameroon", "drc", "burkina_faso", "mali", "niger", "chad", "guinea", "benin", "togo", "gabon", "congo", "djibouti", "comoros", "madagascar", "rwanda", "burundi"],
    "pt": ["mozambique", "angola", "guinea_bissau", "cape_verde", "sao_tome"],
    "rw": ["rwanda"],
}

# Category descriptions
PII_CATEGORIES = {
    "national_id": "Government-issued identification numbers",
    "financial": "Bank accounts, mobile money, payment identifiers",
    "contact": "Phone numbers, email addresses",
    "location": "Postal codes, addresses",
    "document": "Passports, driver's licenses, certificates",
}

# Country code to name mapping
AFRICAN_COUNTRIES = {
    "kenya": "Kenya",
    "nigeria": "Nigeria",
    "ghana": "Ghana",
    "south_africa": "South Africa",
    "uganda": "Uganda",
    "tanzania": "Tanzania",
    "rwanda": "Rwanda",
    "ethiopia": "Ethiopia",
    "egypt": "Egypt",
    "morocco": "Morocco",
    "senegal": "Senegal",
    "ivory_coast": "Ivory Coast",
    "cameroon": "Cameroon",
    "drc": "Democratic Republic of Congo",
    "zambia": "Zambia",
    "zimbabwe": "Zimbabwe",
    "malawi": "Malawi",
    "botswana": "Botswana",
    "namibia": "Namibia",
    "mauritius": "Mauritius",
    "seychelles": "Seychelles",
    "rwanda": "Rwanda",
    "burundi": "Burundi",
    "sudan": "Sudan",
    "south_sudan": "South Sudan",
    "somalia": "Somalia",
    "djibouti": "Djibouti",
    "eritrea": "Eritrea",
    "libya": "Libya",
    "tunisia": "Tunisia",
    "algeria": "Algeria",
    "morocco": "Morocco",
    "mauritania": "Mauritania",
    "mali": "Mali",
    "niger": "Niger",
    "chad": "Chad",
    "burkina_faso": "Burkina Faso",
    "guinea": "Guinea",
    "sierra_leone": "Sierra Leone",
    "liberia": "Liberia",
    "cote_ivoire": "Ivory Coast",
    "ghana": "Ghana",
    "togo": "Togo",
    "benin": "Benin",
    "nigeria": "Nigeria",
}


def get_patterns_by_country(country: str) -> List[PIIPattern]:
    """Get all PII patterns for a specific country."""
    return [p for p in ALL_AFRICAN_PII_PATTERNS if p.country.lower() == country.lower()]


def get_patterns_by_category(category: str) -> List[PIIPattern]:
    """Get all PII patterns for a specific category."""
    return [p for p in ALL_AFRICAN_PII_PATTERNS if p.category == category]


def get_patterns_by_language(language: str) -> List[PIIPattern]:
    """Get all PII patterns for a specific language."""
    return [p for p in ALL_AFRICAN_PII_PATTERNS if p.language == language]


def compile_pii_patterns() -> Dict[str, Pattern]:
    """Compile all PII patterns into a name->pattern mapping."""
    return {p.name: p.pattern for p in ALL_AFRICAN_PII_PATTERNS}


def get_default_pii_policy_rules() -> List[Dict]:
    """Generate default policy rules for African PII protection."""
    rules = []
    for category in PII_CATEGORIES:
        patterns = get_patterns_by_category(category)
        if patterns:
            rules.append({
                "id": f"african-pii-{category}",
                "name": f"African PII Protection: {category.replace('_', ' ').title()}",
                "description": PII_CATEGORIES[category],
                "category": "pii_exposure",
                "severity": "high",
                "mode": "enforce",
                "patterns": [p.name for p in patterns],
            })
    return rules