"""
Prismor Africa Enhanced - African Fintech & Security Extensions

Provides Africa-specific threat intelligence, PII detection, compliance policy packs,
and MCP tools for the Prismor AI agent control plane.
"""

from .threats import (
    ThreatPattern,
    MOBILE_MONEY_FRAUD_PATTERNS,
    FINTECH_SUPPLY_CHAIN_PATTERNS,
    AFRICAN_REGULATORY_PATTERNS,
    ALL_AFRICAN_THREATS,
    THREAT_CATEGORIES,
    SEVERITY_WEIGHTS,
    DEFAULT_AFRICAN_POLICY_RULES,
    get_patterns_by_category,
    get_patterns_by_region,
    get_patterns_by_severity,
    compile_threat_patterns,
)

from .pii import (
    PIIPattern,
    AFRICAN_NATIONAL_IDS,
    AFRICAN_FINANCIAL_IDS,
    AFRICAN_CONTACT_PATTERNS,
    AFRICAN_LOCATION_PATTERNS,
    ALL_AFRICAN_PII_PATTERNS,
    AFRICAN_LANGUAGES,
    AFRICAN_COUNTRIES,
    PII_CATEGORIES,
    get_patterns_by_country,
    get_patterns_by_category as get_pii_patterns_by_category,
    get_patterns_by_language,
    compile_pii_patterns,
    get_default_pii_policy_rules,
)

from .compliance import (
    PolicyPack,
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
    ALL_POLICY_PACKS,
    POLICY_PACK_REGISTRY,
    get_policy_pack,
    get_policy_packs_by_country,
    get_policy_packs_by_region,
    get_all_policy_rules,
    get_default_african_policy_rules,
)

from .mcp_tools import (
    AfricanMCPTool,
    MOBILE_MONEY_TOOLS,
    CURRENCY_TOOLS,
    COMPLIANCE_TOOLS,
    PAYMENT_RAIL_TOOLS,
    MERCHANT_TOOLS,
    BANK_TOOLS,
    FEE_TOOLS,
    CALENDAR_TOOLS,
    SANCTIONS_TOOLS,
    ALL_AFRICAN_MCP_TOOLS,
    MCP_TOOL_CATEGORIES,
    get_tools_by_category,
    get_tools_by_country,
    get_all_tool_definitions,
    get_tools_for_mcp_server,
)

__all__ = [
    # Threats
    "ThreatPattern",
    "MOBILE_MONEY_FRAUD_PATTERNS",
    "FINTECH_SUPPLY_CHAIN_PATTERNS",
    "AFRICAN_REGULATORY_PATTERNS",
    "ALL_AFRICAN_THREATS",
    "THREAT_CATEGORIES",
    "SEVERITY_WEIGHTS",
    "DEFAULT_AFRICAN_POLICY_RULES",
    "get_patterns_by_category",
    "get_patterns_by_region",
    "get_patterns_by_severity",
    "compile_threat_patterns",
    
    # PII
    "PIIPattern",
    "AFRICAN_NATIONAL_IDS",
    "AFRICAN_FINANCIAL_IDS",
    "AFRICAN_CONTACT_PATTERNS",
    "AFRICAN_LOCATION_PATTERNS",
    "ALL_AFRICAN_PII_PATTERNS",
    "AFRICAN_LANGUAGES",
    "AFRICAN_COUNTRIES",
    "PII_CATEGORIES",
    "get_patterns_by_country",
    "get_pii_patterns_by_category",
    "get_patterns_by_language",
    "compile_pii_patterns",
    "get_default_pii_policy_rules",
    
    # Compliance
    "PolicyPack",
    "KENYA_POLICY_PACK",
    "NIGERIA_POLICY_PACK",
    "GHANA_POLICY_PACK",
    "SOUTH_AFRICA_POLICY_PACK",
    "RWANDA_POLICY_PACK",
    "UGANDA_POLICY_PACK",
    "TANZANIA_POLICY_PACK",
    "EAC_POLICY_PACK",
    "ECOWAS_POLICY_PACK",
    "SADC_POLICY_PACK",
    "AU_POLICY_PACK",
    "ALL_POLICY_PACKS",
    "POLICY_PACK_REGISTRY",
    "get_policy_pack",
    "get_policy_packs_by_country",
    "get_policy_packs_by_region",
    "get_all_policy_rules",
    "get_default_african_policy_rules",
    
    # MCP Tools
    "AfricanMCPTool",
    "MOBILE_MONEY_TOOLS",
    "CURRENCY_TOOLS",
    "COMPLIANCE_TOOLS",
    "PAYMENT_RAIL_TOOLS",
    "MERCHANT_TOOLS",
    "BANK_TOOLS",
    "FEE_TOOLS",
    "CALENDAR_TOOLS",
    "SANCTIONS_TOOLS",
    "ALL_AFRICAN_MCP_TOOLS",
    "MCP_TOOL_CATEGORIES",
    "get_tools_by_category",
    "get_tools_by_country",
    "get_all_tool_definitions",
    "get_tools_for_mcp_server",
]

# Version
__version__ = "1.0.0"
__author__ = "George Nakisisa"
__company__ = "GICT Africa Technologies"