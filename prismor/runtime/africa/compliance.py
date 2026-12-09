"""
African Compliance Policy Packs for Prismor

Pre-built policy configurations for African regulatory frameworks:
- Kenya: Data Protection Act, CBK Guidelines, KRA Compliance
- Nigeria: NDPR, CBN Guidelines, NCC Regulations
- Ghana: Data Protection Act, BoG Guidelines
- South Africa: POPIA, FICA, PAIA
- Rwanda: Data Protection Law, BNR Guidelines
- Uganda: Data Protection Act, BoU Guidelines
- Tanzania: Data Protection Act, BoT Guidelines
- Regional: AU Convention, EAC, ECOWAS, SADC
"""

from typing import Dict, List, Any
from dataclasses import dataclass, field


@dataclass
class PolicyPack:
    """A compliance policy pack for a specific jurisdiction."""
    id: str
    name: str
    country: str
    region: str
    regulations: List[str]
    description: str
    rules: List[Dict[str, Any]] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    version: str = "1.0.0"


# Kenya Policy Pack
KENYA_POLICY_PACK = PolicyPack(
    id="kenya-compliance",
    name="Kenya Regulatory Compliance",
    country="kenya",
    region="east_africa",
    regulations=[
        "Data Protection Act 2019",
        "Central Bank of Kenya (CBK) Guidelines",
        "Kenya Revenue Authority (KRA) Compliance",
        "Capital Markets Authority (CMA) Regulations",
        "Communications Authority (CA) Licensing",
        "National Payment System Act 2011",
    ],
    description="Comprehensive compliance for Kenyan fintech and digital services",
    tags=["data_protection", "fintech", "payments", "tax", "telecom"],
    rules=[
        {
            "id": "kenya-kra-pin-protection",
            "name": "KRA PIN Protection",
            "description": "Prevent exposure of Kenya Revenue Authority PINs",
            "mode": "enforce",
            "patterns": ["kenya_kra_pin"],
            "category": "pii_exposure",
        },
        {
            "id": "kenya-mobile-money-fraud",
            "name": "Kenya Mobile Money Fraud Prevention",
            "description": "Detect M-Pesa, Airtel Money, and other mobile money fraud",
            "mode": "enforce",
            "patterns": ["mpesa_sim_swap", "mpesa_reversal_fraud", "airtel_money_fraud"],
            "category": "mobile_money_fraud",
        },
        {
            "id": "kenya-cbk-guidelines",
            "name": "CBK Payment Service Provider Compliance",
            "description": "Ensure compliance with CBK PSP guidelines",
            "mode": "observe",
            "patterns": ["kenya_phone", "mpesa_phone", "airtel_money_kenya"],
            "category": "regulatory_compliance",
        },
        {
            "id": "kenya-data-protection-act",
            "name": "Data Protection Act 2019 Compliance",
            "description": "Protect personal data per Kenyan DPA",
            "mode": "enforce",
            "patterns": ["kenya_kra_pin", "kenya_national_id", "kenya_huduma_number"],
            "category": "pii_exposure",
        },
    ],
)

# Nigeria Policy Pack
NIGERIA_POLICY_PACK = PolicyPack(
    id="nigeria-compliance",
    name="Nigeria Regulatory Compliance",
    country="nigeria",
    region="west_africa",
    regulations=[
        "Nigeria Data Protection Regulation (NDPR) 2019",
        "Central Bank of Nigeria (CBN) Guidelines",
        "Nigerian Communications Commission (NCC) Regulations",
        "Securities and Exchange Commission (SEC) Rules",
        "FIRS Tax Compliance",
        "Bank Verification Number (BVN) Framework",
    ],
    description="Comprehensive compliance for Nigerian fintech and digital services",
    tags=["data_protection", "fintech", "payments", "tax", "telecom", "bvn"],
    rules=[
        {
            "id": "nigeria-bvn-protection",
            "name": "BVN Protection",
            "description": "Prevent exposure of Bank Verification Numbers",
            "mode": "enforce",
            "patterns": ["nigerian_bvn_exposure"],
            "category": "pii_exposure",
        },
        {
            "id": "nigeria-nin-protection",
            "name": "NIN Protection",
            "description": "Prevent exposure of National Identification Numbers",
            "mode": "enforce",
            "patterns": ["nigeria_nin"],
            "category": "pii_exposure",
        },
        {
            "id": "nigeria-mobile-money-fraud",
            "name": "Nigeria Mobile Money Fraud Prevention",
            "description": "Detect Paga, OPay, MTN MoMo, and other mobile money fraud",
            "mode": "enforce",
            "patterns": ["paga_fraud", "opay_fraud", "mtn_momo_phishing", "flutterwave_phishing", "paystack_credential_leak"],
            "category": "mobile_money_fraud",
        },
        {
            "id": "nigeria-ndpr-compliance",
            "name": "NDPR 2019 Compliance",
            "description": "Protect personal data per Nigerian Data Protection Regulation",
            "mode": "enforce",
            "patterns": ["nigerian_bvn_exposure", "nigeria_nin", "nigeria_voters_card"],
            "category": "pii_exposure",
        },
    ],
)

# Ghana Policy Pack
GHANA_POLICY_PACK = PolicyPack(
    id="ghana-compliance",
    name="Ghana Regulatory Compliance",
    country="ghana",
    region="west_africa",
    regulations=[
        "Data Protection Act 2012 (Act 843)",
        "Bank of Ghana (BoG) Payment Systems Guidelines",
        "National Communications Authority (NCA) Regulations",
        "Ghana Revenue Authority (GRA) Compliance",
        "Cybersecurity Act 2020 (Act 1038)",
    ],
    description="Comprehensive compliance for Ghanaian fintech and digital services",
    tags=["data_protection", "fintech", "payments", "cybersecurity", "tax"],
    rules=[
        {
            "id": "ghana-card-protection",
            "name": "Ghana Card Protection",
            "description": "Prevent exposure of Ghana Card national IDs",
            "mode": "enforce",
            "patterns": ["ghana_card"],
            "category": "pii_exposure",
        },
        {
            "id": "ghana-mobile-money-fraud",
            "name": "Ghana Mobile Money Fraud Prevention",
            "description": "Detect MTN MoMo, Airtel Money, Vodafone Cash fraud",
            "mode": "enforce",
            "patterns": ["mtn_momo_phishing", "airtel_money_fraud"],
            "category": "mobile_money_fraud",
        },
        {
            "id": "ghana-data-protection-act",
            "name": "Data Protection Act 2012 Compliance",
            "description": "Protect personal data per Ghana DPA",
            "mode": "enforce",
            "patterns": ["ghana_card", "ghana_voters_id"],
            "category": "pii_exposure",
        },
    ],
)

# South Africa Policy Pack
SOUTH_AFRICA_POLICY_PACK = PolicyPack(
    id="south_africa-compliance",
    name="South Africa Regulatory Compliance",
    country="south_africa",
    region="southern_africa",
    regulations=[
        "Protection of Personal Information Act (POPIA) 2013",
        "Financial Intelligence Centre Act (FICA) 2001",
        "Promotion of Access to Information Act (PAIA) 2000",
        "National Credit Act (NCA) 2005",
        "South African Reserve Bank (SARB) Guidelines",
        "Financial Sector Conduct Authority (FSCA) Regulations",
    ],
    description="Comprehensive compliance for South African fintech and digital services",
    tags=["data_protection", "fintech", "aml", "credit", "payments", "popia"],
    rules=[
        {
            "id": "south_africa-id-protection",
            "name": "South African ID Protection",
            "description": "Prevent exposure of South African ID numbers",
            "mode": "enforce",
            "patterns": ["south_africa_id"],
            "category": "pii_exposure",
        },
        {
            "id": "south_africa-popia-compliance",
            "name": "POPIA Compliance",
            "description": "Protect personal information per POPIA",
            "mode": "enforce",
            "patterns": ["south_africa_id", "south_africa_passport", "south_africa_bank_account"],
            "category": "pii_exposure",
        },
        {
            "id": "south_africa-fica-compliance",
            "name": "FICA AML Compliance",
            "description": "Anti-money laundering per FICA",
            "mode": "observe",
            "patterns": ["south_africa_bank_account", "african_swift"],
            "category": "regulatory_compliance",
        },
    ],
)

# Rwanda Policy Pack
RWANDA_POLICY_PACK = PolicyPack(
    id="rwanda-compliance",
    name="Rwanda Regulatory Compliance",
    country="rwanda",
    region="east_africa",
    regulations=[
        "Law No. 058/2021 on Personal Data Protection",
        "National Bank of Rwanda (BNR) Guidelines",
        "Rwanda Utilities Regulatory Authority (RURA) Regulations",
        "Rwanda Revenue Authority (RRA) Compliance",
    ],
    description="Comprehensive compliance for Rwandan fintech and digital services",
    tags=["data_protection", "fintech", "payments", "tax"],
    rules=[
        {
            "id": "rwanda-national-id-protection",
            "name": "Rwanda National ID Protection",
            "description": "Protect Rwanda National IDs (16 digits)",
            "mode": "enforce",
            "patterns": ["rwanda_national_id"],
            "category": "pii_exposure",
        },
        {
            "id": "rwanda-data-protection-law",
            "name": "Rwanda Data Protection Law 2021 Compliance",
            "description": "Comply with Law No. 058/2021",
            "mode": "enforce",
            "patterns": ["rwanda_national_id", "rwanda_phone"],
            "category": "pii_exposure",
        },
    ],
)

# Uganda Policy Pack
UGANDA_POLICY_PACK = PolicyPack(
    id="uganda-compliance",
    name="Uganda Regulatory Compliance",
    country="uganda",
    region="east_africa",
    regulations=[
        "Data Protection and Privacy Act 2019",
        "Bank of Uganda (BoU) Guidelines",
        "Uganda Communications Commission (UCC) Regulations",
        "Uganda Revenue Authority (URA) Compliance",
    ],
    description="Comprehensive compliance for Ugandan fintech and digital services",
    tags=["data_protection", "fintech", "payments", "tax"],
    rules=[
        {
            "id": "uganda-nin-protection",
            "name": "Uganda NIN Protection",
            "description": "Protect Uganda National Identification Numbers",
            "mode": "enforce",
            "patterns": ["uganda_nin"],
            "category": "pii_exposure",
        },
        {
            "id": "uganda-mobile-money-fraud",
            "name": "Uganda Mobile Money Fraud Prevention",
            "description": "Detect MTN MoMo, Airtel Money Uganda fraud",
            "mode": "enforce",
            "patterns": ["mtn_momo_phishing", "airtel_money_uganda"],
            "category": "mobile_money_fraud",
        },
        {
            "id": "uganda-data-protection-act",
            "name": "Data Protection and Privacy Act 2019 Compliance",
            "description": "Comply with Uganda DPA",
            "mode": "enforce",
            "patterns": ["uganda_nin", "uganda_phone"],
            "category": "pii_exposure",
        },
    ],
)

# Tanzania Policy Pack
TANZANIA_POLICY_PACK = PolicyPack(
    id="tanzania-compliance",
    name="Tanzania Regulatory Compliance",
    country="tanzania",
    region="east_africa",
    regulations=[
        "Personal Data Protection Act 2022",
        "Bank of Tanzania (BoT) Guidelines",
        "Tanzania Communications Regulatory Authority (TCRA) Regulations",
        "Tanzania Revenue Authority (TRA) Compliance",
    ],
    description="Comprehensive compliance for Tanzanian fintech and digital services",
    tags=["data_protection", "fintech", "payments", "tax"],
    rules=[
        {
            "id": "tanzania-nida-protection",
            "name": "Tanzania NIDA Protection",
            "description": "Protect Tanzania NIDA National IDs (20 digits)",
            "mode": "enforce",
            "patterns": ["tanzania_nida"],
            "category": "pii_exposure",
        },
        {
            "id": "tanzania-mobile-money-fraud",
            "name": "Tanzania Mobile Money Fraud Prevention",
            "description": "Detect M-Pesa Tanzania, Tigo Pesa, HaloPesa, Airtel Money fraud",
            "mode": "enforce",
            "patterns": ["vodacom_mpesa_fraud", "tigo_pesa_fraud", "halopesa_fraud", "airtel_money_fraud"],
            "category": "mobile_money_fraud",
        },
        {
            "id": "tanzania-data-protection-act",
            "name": "Personal Data Protection Act 2022 Compliance",
            "description": "Comply with Tanzania PDPA",
            "mode": "enforce",
            "patterns": ["tanzania_nida", "tanzania_phone"],
            "category": "pii_exposure",
        },
    ],
)

# Regional Policy Packs

# East African Community (EAC)
EAC_POLICY_PACK = PolicyPack(
    id="eac-compliance",
    name="East African Community Regional Compliance",
    country="eac",
    region="east_africa",
    regulations=[
        "EAC Data Protection Framework",
        "East African Payment System (EAPS)",
        "EAC Cybersecurity Framework",
    ],
    description="Regional compliance for EAC member states (Kenya, Uganda, Tanzania, Rwanda, Burundi, DRC, South Sudan)",
    tags=["regional", "payments", "data_protection", "cybersecurity"],
    rules=[
        {
            "id": "eac-cross-border-payments",
            "name": "EAC Cross-Border Payment Protection",
            "description": "Protect cross-border mobile money transactions",
            "mode": "observe",
            "patterns": ["mpesa_phone", "mtn_momo_uganda", "airtel_money_kenya", "airtel_money_uganda"],
            "category": "regulatory_compliance",
        },
    ],
)

# Economic Community of West African States (ECOWAS)
ECOWAS_POLICY_PACK = PolicyPack(
    id="ecowas-compliance",
    name="ECOWAS Regional Compliance",
    country="ecowas",
    region="west_africa",
    regulations=[
        "ECOWAS Supplementary Act on Personal Data Protection",
        "ECOWAS Cybersecurity Framework",
        "West African Monetary Zone (WAMZ) Guidelines",
    ],
    description="Regional compliance for ECOWAS member states",
    tags=["regional", "data_protection", "cybersecurity", "payments"],
    rules=[
        {
            "id": "ecowas-data-protection",
            "name": "ECOWAS Data Protection",
            "description": "Regional personal data protection",
            "mode": "enforce",
            "patterns": ["nigerian_bvn_exposure", "ghana_card"],
            "category": "pii_exposure",
        },
    ],
)

# Southern African Development Community (SADC)
SADC_POLICY_PACK = PolicyPack(
    id="sadc-compliance",
    name="SADC Regional Compliance",
    country="sadc",
    region="southern_africa",
    regulations=[
        "SADC Model Law on Data Protection",
        "SADC Payment System Framework",
    ],
    description="Regional compliance for SADC member states",
    tags=["regional", "data_protection", "payments"],
    rules=[
        {
            "id": "sadc-data-protection",
            "name": "SADC Data Protection",
            "description": "Regional data protection per SADC model law",
            "mode": "enforce",
            "patterns": ["south_africa_id", "zimbabwe_id"],
            "category": "pii_exposure",
        },
    ],
)

# African Union (AU) Convention
AU_POLICY_PACK = PolicyPack(
    id="au-compliance",
    name="African Union Convention on Cybersecurity and Personal Data Protection",
    country="africa",
    region="africa",
    regulations=[
        "AU Convention on Cyber Security and Personal Data Protection (Malabo Convention)",
        "African Union Data Policy Framework",
    ],
    description="Continental compliance per AU Malabo Convention",
    tags=["continental", "cybersecurity", "data_protection", "malabo_convention"],
    rules=[
        {
            "id": "au-malabo-convention",
            "name": "Malabo Convention Compliance",
            "description": "Comply with AU Convention on Cyber Security and Personal Data Protection",
            "mode": "observe",
            "patterns": [
                "kenya_kra_pin", "nigerian_bvn_exposure", "ghana_card",
                "south_africa_id", "rwanda_national_id", "uganda_nin",
                "tanzania_nida", "zimbabwe_id", "ethiopia_national_id"
            ],
            "category": "pii_exposure",
        },
    ],
)

# All policy packs
ALL_POLICY_PACKS = [
    KENYA_POLICY_PACK,
    NIGERIA_POLICY_PACK,
    GHANA_POLICY_PACK,
    SOUTH_AFRICA_POLICY_PACK,
    RWANDA_POLICY_PACK,
    UGANDA_POLICY_PACK,
    TANZANIA_POLICY_PACK,
    EAC_POLICY_PACK,
    ECOWAS_POLICY_PACK,
    SADC_POLICY_PACK,
    AU_POLICY_PACK,
]

# Policy pack registry by country/region
POLICY_PACK_REGISTRY = {pack.id: pack for pack in ALL_POLICY_PACKS}


def get_policy_pack(pack_id: str):
    """Get a policy pack by ID."""
    return POLICY_PACK_REGISTRY.get(pack_id)


def get_policy_packs_by_country(country: str) -> List[PolicyPack]:
    """Get all policy packs for a specific country."""
    return [p for p in ALL_POLICY_PACKS if p.country.lower() == country.lower()]


def get_policy_packs_by_region(region: str) -> List[PolicyPack]:
    """Get all policy packs for a specific region."""
    return [p for p in ALL_POLICY_PACKS if p.region.lower() == region.lower()]


def get_all_policy_rules() -> List[Dict]:
    """Get all rules from all policy packs."""
    rules = []
    for pack in ALL_POLICY_PACKS:
        for rule in pack.rules:
            rule_with_pack = rule.copy()
            rule_with_pack["policy_pack"] = pack.id
            rule_with_pack["country"] = pack.country
            rule_with_pack["region"] = pack.region
            rules.append(rule_with_pack)
    return rules


def get_default_african_policy_rules() -> List[Dict]:
    """Get default African policy rules for quick setup."""
    # Return high-priority rules from major economies
    priority_packs = [
        "kenya-compliance",
        "nigeria-compliance", 
        "ghana-compliance",
        "south_africa-compliance",
        "au-compliance",
    ]
    
    rules = []
    for pack_id in priority_packs:
        pack = get_policy_pack(pack_id)
        if pack:
            for rule in pack.rules:
                if rule.get("mode") == "enforce":
                    rule_with_pack = rule.copy()
                    rule_with_pack["policy_pack"] = pack.id
                    rules.append(rule_with_pack)
    return rules