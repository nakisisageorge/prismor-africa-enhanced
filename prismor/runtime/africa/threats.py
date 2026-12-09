"""
African Threat Intelligence Module for Prismor

Provides threat intelligence patterns specific to African fintech, mobile money,
and digital ecosystems.
"""

import re
from typing import Dict, List, Pattern, Optional
from dataclasses import dataclass, field


@dataclass
class ThreatPattern:
    """A threat detection pattern with metadata."""
    name: str
    pattern: Pattern
    category: str
    severity: str  # low, medium, high, critical
    description: str
    region: str = "africa"
    references: List[str] = field(default_factory=list)


# African Mobile Money Fraud Patterns
MOBILE_MONEY_FRAUD_PATTERNS = [
    ThreatPattern(
        name="mpesa_sim_swap",
        pattern=re.compile(r'(sim\s*swap|simswap).*?(mpesa|m-pesa|safaricom)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="critical",
        description="M-Pesa SIM swap fraud attempt detected",
        region="kenya",
        references=["https://www.safaricom.co.ke/personal/m-pesa/security"]
    ),
    ThreatPattern(
        name="mpesa_reversal_fraud",
        pattern=re.compile(r'(reversal|reverse).*?(mpesa|m-pesa).*?(fraud|scam|fake)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="high",
        description="M-Pesa reversal fraud social engineering",
        region="kenya",
    ),
    ThreatPattern(
        name="mtn_momo_phishing",
        pattern=re.compile(r'(mtn\s*momo|mtn\s*mobile\s*money).*?(pin|password|otp|verify).*?(share|send|give)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="critical",
        description="MTN MoMo PIN/OTP phishing attempt",
        region="ghana,nigeria,uganda,south_africa",
    ),
    ThreatPattern(
        name="airtel_money_fraud",
        pattern=re.compile(r'(airtel\s*money|airtelmoney).*?(pin|otp|password).*?(share|send|confirm)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="critical",
        description="Airtel Money credential phishing",
        region="kenya,uganda,tanzania,malawi,zambia",
    ),
    ThreatPattern(
        name="orange_money_scam",
        pattern=re.compile(r'(orange\s*money).*?(pin|code|otp).*?(verify|confirm|validate)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="high",
        description="Orange Money verification scam",
        region="senegal,ivory_coast,mali,burkina_faso",
    ),
    ThreatPattern(
        name="wave_fraud",
        pattern=re.compile(r'(wave).*?(pin|otp|password).*?(share|send|verify)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="high",
        description="Wave mobile money credential theft",
        region="senegal,ivory_coast",
    ),
    ThreatPattern(
        name="ecocash_fraud",
        pattern=re.compile(r'(ecocash).*?(pin|otp).*?(share|send|verify)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="critical",
        description="EcoCash PIN/OTP phishing",
        region="zimbabwe",
    ),
    ThreatPattern(
        name="paga_fraud",
        pattern=re.compile(r'(paga).*?(pin|password|otp).*?(share|send)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="high",
        description="Paga credential phishing",
        region="nigeria",
    ),
    ThreatPattern(
        name="opay_fraud",
        pattern=re.compile(r'(opay).*?(pin|password|otp).*?(share|send|verify)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="high",
        description="OPay credential theft attempt",
        region="nigeria,egypt",
    ),
    ThreatPattern(
        name="flutterwave_phishing",
        pattern=re.compile(r'(flutterwave|rave).*?(api\s*key|secret|webhook).*?(share|expose|leak)', re.IGNORECASE),
        category="fintech_supply_chain",
        severity="critical",
        description="Flutterwave API credential exposure",
        region="nigeria,kenya,ghana,south_africa,uganda",
    ),
    ThreatPattern(
        name="paystack_credential_leak",
        pattern=re.compile(r'(paystack).*?(secret\s*key|public\s*key|webhook).*?(expose|leak|share)', re.IGNORECASE),
        category="fintech_supply_chain",
        severity="critical",
        description="Paystack API credential exposure",
        region="nigeria,ghana,south_africa",
    ),
    ThreatPattern(
        name="chippercash_fraud",
        pattern=re.compile(r'(chipper\s*cash|chippercash).*?(pin|otp|password).*?(share|send)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="high",
        description="Chipper Cash credential phishing",
        region="uganda,ghana,kenya,nigeria,tanzania",
    ),
    ThreatPattern(
        name="worldremit_scam",
        pattern=re.compile(r'(worldremit).*?(login|password|otp).*?(verify|confirm|share)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="high",
        description="WorldRemit account takeover attempt",
        region="kenya,ghana,nigeria,uganda,zimbabwe",
    ),
    ThreatPattern(
        name="vodacom_mpesa_fraud",
        pattern=re.compile(r'(vodacom|m-pesa|mpesa).*?(tanzania|drc|lesotho|mozambique).*?(pin|otp)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="critical",
        description="Vodacom M-Pesa credential phishing",
        region="tanzania,drc,lesotho,mozambique",
    ),
    ThreatPattern(
        name="tigo_pesa_fraud",
        pattern=re.compile(r'(tigo\s*pesa|tigopesa).*?(pin|otp|password).*?(share|send)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="high",
        description="Tigo Pesa credential theft",
        region="tanzania,ghana,rwanda",
    ),
    ThreatPattern(
        name="halopesa_fraud",
        pattern=re.compile(r'(halo\s*pesa|halopesa).*?(pin|otp).*?(verify|share)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="high",
        description="HaloPesa credential phishing",
        region="tanzania",
    ),
    ThreatPattern(
        name="eazzy_pay_fraud",
        pattern=re.compile(r'(eazzy\s*pay|eazzypay).*?(pin|otp).*?(share|verify)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="high",
        description="Eazzy Pay (Equity Bank) credential theft",
        region="kenya",
    ),
    ThreatPattern(
        name="mpawa_fraud",
        pattern=re.compile(r'(m-pawa|mpawa).*?(pin|otp).*?(share|send)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="medium",
        description="M-Pawa savings/loan credential phishing",
        region="tanzania",
    ),
    ThreatPattern(
        name="mokash_fraud",
        pattern=re.compile(r'(mo\s*kash|mokash).*?(pin|otp).*?(share|verify)', re.IGNORECASE),
        category="mobile_money_fraud",
        severity="medium",
        description="MoKash (MTN Uganda) credential phishing",
        region="uganda",
    ),
]

# African Fintech Supply Chain Threats
FINTECH_SUPPLY_CHAIN_PATTERNS = [
    ThreatPattern(
        name="npm_malicious_package_africa",
        pattern=re.compile(r'(npm|pip|composer).*?(install|add).*?(mpesa|mtn|airtel|flutterwave|paystack|chipper|paga|opay|wave|ecocash)', re.IGNORECASE),
        category="supply_chain",
        severity="high",
        description="Suspicious fintech package installation",
        region="africa",
    ),
    ThreatPattern(
        name="fake_sdk_injection",
        pattern=re.compile(r'(sdk|library).*?(mpesa|daraja|momo|flutterwave|paystack).*?(unofficial|fake|modified)', re.IGNORECASE),
        category="supply_chain",
        severity="critical",
        description="Unofficial/fake fintech SDK detection",
        region="africa",
    ),
]

# African Regulatory Compliance Patterns
AFRICAN_REGULATORY_PATTERNS = [
    ThreatPattern(
        name="kra_pin_exposure",
        pattern=re.compile(r'(kra|kenya\s*revenue).*?(pin|personal\s*identification).*?[A-Z]\d{9}[A-Z]', re.IGNORECASE),
        category="pii_exposure",
        severity="high",
        description="Kenya Revenue Authority PIN exposure",
        region="kenya",
    ),
    ThreatPattern(
        name="nigerian_bvn_exposure",
        pattern=re.compile(r'(bvn|bank\s*verification\s*number).*?\d{11}', re.IGNORECASE),
        category="pii_exposure",
        severity="critical",
        description="Nigerian Bank Verification Number exposure",
        region="nigeria",
    ),
    ThreatPattern(
        name="ghana_card_exposure",
        pattern=re.compile(r'(ghana\s*card|national\s*id).*?\d{15}', re.IGNORECASE),
        category="pii_exposure",
        severity="high",
        description="Ghana Card national ID exposure",
        region="ghana",
    ),
    ThreatPattern(
        name="sa_id_exposure",
        pattern=re.compile(r'(sa\s*id|south\s*africa\s*id).*?\d{13}', re.IGNORECASE),
        category="pii_exposure",
        severity="high",
        description="South African ID number exposure",
        region="south_africa",
    ),
    ThreatPattern(
        name="nida_exposure",
        pattern=re.compile(r'(nida|tanzania\s*id).*?\d{20}', re.IGNORECASE),
        category="pii_exposure",
        severity="high",
        description="Tanzania NIDA national ID exposure",
        region="tanzania",
    ),
    ThreatPattern(
        name="nrc_exposure",
        pattern=re.compile(r'(nrc|zambia\s*id).*?\d{6}/\d{2}/\d{1}', re.IGNORECASE),
        category="pii_exposure",
        severity="medium",
        description="Zambia National Registration Card exposure",
        region="zambia",
    ),
    ThreatPattern(
        name="uganda_nin_exposure",
        pattern=re.compile(r'(nin|uganda\s*national\s*id).*?\d{14}', re.IGNORECASE),
        category="pii_exposure",
        severity="high",
        description="Uganda National Identification Number exposure",
        region="uganda",
    ),
]

# All African threat patterns combined
ALL_AFRICAN_THREATS = (
    MOBILE_MONEY_FRAUD_PATTERNS +
    FINTECH_SUPPLY_CHAIN_PATTERNS +
    AFRICAN_REGULATORY_PATTERNS
)

# Pattern categories for policy configuration
THREAT_CATEGORIES = {
    "mobile_money_fraud": "Mobile money fraud and credential phishing",
    "fintech_supply_chain": "Fintech supply chain and SDK threats",
    "pii_exposure": "African PII and regulatory identifier exposure",
    "regulatory_compliance": "African regulatory compliance violations",
}

# Severity mapping
SEVERITY_WEIGHTS = {
    "low": 1,
    "medium": 3,
    "high": 7,
    "critical": 15,
}

# Default policy rules for African threats
DEFAULT_AFRICAN_POLICY_RULES = [
    {
        "id": "african-mobile-money-fraud",
        "name": "African Mobile Money Fraud Detection",
        "description": "Detects mobile money credential phishing across African providers",
        "category": "mobile_money_fraud",
        "severity": "critical",
        "mode": "enforce",
        "patterns": [p.name for p in MOBILE_MONEY_FRAUD_PATTERNS],
    },
    {
        "id": "african-fintech-supply-chain",
        "name": "African Fintech Supply Chain Protection",
        "description": "Blocks malicious fintech packages and fake SDKs",
        "category": "fintech_supply_chain",
        "severity": "high",
        "mode": "enforce",
        "patterns": [p.name for p in FINTECH_SUPPLY_CHAIN_PATTERNS],
    },
    {
        "id": "african-pii-protection",
        "name": "African PII Protection",
        "description": "Prevents exposure of African regulatory identifiers",
        "category": "pii_exposure",
        "severity": "high",
        "mode": "enforce",
        "patterns": [p.name for p in AFRICAN_REGULATORY_PATTERNS],
    },
]


def get_patterns_by_category(category: str) -> List[ThreatPattern]:
    """Get all patterns for a specific category."""
    return [p for p in ALL_AFRICAN_THREATS if p.category == category]


def get_patterns_by_region(region: str) -> List[ThreatPattern]:
    """Get all patterns for a specific region."""
    return [p for p in ALL_AFRICAN_THREATS if region.lower() in p.region.lower()]


def get_patterns_by_severity(severity: str) -> List[ThreatPattern]:
    """Get all patterns for a specific severity."""
    return [p for p in ALL_AFRICAN_THREATS if p.severity == severity]


def compile_threat_patterns() -> Dict[str, Pattern]:
    """Compile all threat patterns into a name->pattern mapping."""
    return {p.name: p.pattern for p in ALL_AFRICAN_THREATS}