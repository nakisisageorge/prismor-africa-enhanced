"""
African MCP Tools for Prismor

Provides MCP (Model Context Protocol) tools specific to African fintech,
mobile money, and regulatory compliance.
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
import json


@dataclass
class AfricanMCPTool:
    """An MCP tool definition for African fintech operations."""
    name: str
    description: str
    parameters: Dict[str, Any]
    category: str
    countries: List[str] = field(default_factory=lambda: ["africa"])
    permissions: List[str] = field(default_factory=list)
    rate_limit: Optional[int] = None


# Mobile Money Lookup Tools
MOBILE_MONEY_TOOLS = [
    AfricanMCPTool(
        name="africa_mobile_money_lookup",
        description="Look up mobile money provider information for a phone number across African countries",
        parameters={
            "type": "object",
            "properties": {
                "phone_number": {
                    "type": "string",
                    "description": "Phone number in international format (e.g., +254712345678)",
                },
                "country": {
                    "type": "string",
                    "description": "ISO country code (optional, will auto-detect from phone number)",
                    "enum": ["KE", "NG", "GH", "ZA", "UG", "TZ", "RW", "ET", "EG", "MA", "SN", "CI", "CM", "ZW", "ZM", "MW", "BW", "NA", "MU", "SC"],
                },
            },
            "required": ["phone_number"],
        },
        category="mobile_money",
        countries=["KE", "NG", "GH", "ZA", "UG", "TZ", "RW", "ET", "EG", "MA", "SN", "CI", "CM", "ZW", "ZM", "MW", "BW", "NA", "MU", "SC"],
        permissions=["mobile_money:read"],
        rate_limit=100,
    ),
    AfricanMCPTool(
        name="africa_mobile_money_validate",
        description="Validate a mobile money transaction or phone number format",
        parameters={
            "type": "object",
            "properties": {
                "phone_number": {
                    "type": "string",
                    "description": "Phone number to validate",
                },
                "provider": {
                    "type": "string",
                    "description": "Expected provider (mpesa, mtn_momo, airtel_money, orange_money, ecocash, paga, opay, wave, vodacom_mpesa, tigo_pesa, halopesa, eazzy_pay, mpawa, mokash)",
                    "enum": ["mpesa", "mtn_momo", "airtel_money", "orange_money", "ecocash", "paga", "opay", "wave", "vodacom_mpesa", "tigo_pesa", "halopesa", "eazzy_pay", "mpawa", "mokash"],
                },
                "amount": {
                    "type": "number",
                    "description": "Transaction amount (optional)",
                },
                "currency": {
                    "type": "string",
                    "description": "Currency code (KES, NGN, GHS, ZAR, UGX, TZS, RWF, ETB, EGP, MAD, XOF, XAF, etc.)",
                },
            },
            "required": ["phone_number"],
        },
        category="mobile_money",
        countries=["africa"],
        permissions=["mobile_money:validate"],
        rate_limit=200,
    ),
    AfricanMCPTool(
        name="africa_mobile_money_providers",
        description="List all supported mobile money providers for a country",
        parameters={
            "type": "object",
            "properties": {
                "country": {
                    "type": "string",
                    "description": "ISO country code",
                    "enum": ["KE", "NG", "GH", "ZA", "UG", "TZ", "RW", "ET", "EG", "MA", "SN", "CI", "CM", "ZW", "ZM", "MW", "BW", "NA", "MU", "SC"],
                },
            },
            "required": ["country"],
        },
        category="mobile_money",
        countries=["africa"],
        permissions=["mobile_money:read"],
        rate_limit=50,
    ),
]

# Currency Conversion Tools
CURRENCY_TOOLS = [
    AfricanMCPTool(
        name="africa_currency_convert",
        description="Convert between African currencies using current exchange rates",
        parameters={
            "type": "object",
            "properties": {
                "amount": {
                    "type": "number",
                    "description": "Amount to convert",
                },
                "from_currency": {
                    "type": "string",
                    "description": "Source currency code",
                    "enum": ["KES", "NGN", "GHS", "ZAR", "UGX", "TZS", "RWF", "ETB", "EGP", "MAD", "XOF", "XAF", "ZMW", "MWK", "BWP", "NAD", "MUR", "SCR", "KMF", "TND", "DZD", "USD", "EUR", "GBP"],
                },
                "to_currency": {
                    "type": "string",
                    "description": "Target currency code",
                    "enum": ["KES", "NGN", "GHS", "ZAR", "UGX", "TZS", "RWF", "ETB", "EGP", "MAD", "XOF", "XAF", "ZMW", "MWK", "BWP", "NAD", "MUR", "SCR", "KMF", "TND", "DZD", "USD", "EUR", "GBP"],
                },
                "date": {
                    "type": "string",
                    "description": "Exchange rate date (YYYY-MM-DD, default: latest)",
                },
            },
            "required": ["amount", "from_currency", "to_currency"],
        },
        category="currency",
        countries=["africa"],
        permissions=["currency:convert"],
        rate_limit=500,
    ),
    AfricanMCPTool(
        name="africa_currency_rates",
        description="Get current exchange rates for African currencies",
        parameters={
            "type": "object",
            "properties": {
                "base_currency": {
                    "type": "string",
                    "description": "Base currency (default: USD)",
                    "default": "USD",
                },
                "target_currencies": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Target currencies (default: all African currencies)",
                },
            },
        },
        category="currency",
        countries=["africa"],
        permissions=["currency:read"],
        rate_limit=100,
    ),
]

# Regulatory Compliance Tools
COMPLIANCE_TOOLS = [
    AfricanMCPTool(
        name="africa_compliance_check",
        description="Check regulatory compliance for a fintech operation in an African country",
        parameters={
            "type": "object",
            "properties": {
                "country": {
                    "type": "string",
                    "description": "ISO country code",
                    "enum": ["KE", "NG", "GH", "ZA", "UG", "TZ", "RW", "ET", "EG", "MA", "SN", "CI"],
                },
                "operation_type": {
                    "type": "string",
                    "description": "Type of operation",
                    "enum": ["mobile_money", "payment_gateway", "lending", "investment", "remittance", "banking", "insurance"],
                },
                "data_types": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Types of data being processed",
                },
            },
            "required": ["country", "operation_type"],
        },
        category="compliance",
        countries=["KE", "NG", "GH", "ZA", "UG", "TZ", "RW", "ET", "EG", "MA", "SN", "CI"],
        permissions=["compliance:check"],
        rate_limit=50,
    ),
    AfricanMCPTool(
        name="africa_regulatory_requirements",
        description="Get regulatory requirements for a specific African jurisdiction",
        parameters={
            "type": "object",
            "properties": {
                "country": {
                    "type": "string",
                    "description": "ISO country code or region (eac, ecowas, sadc, au)",
                    "enum": ["KE", "NG", "GH", "ZA", "UG", "TZ", "RW", "ET", "EG", "MA", "SN", "CI", "CM", "ZW", "ZM", "MW", "BW", "NA", "MU", "SC", "eac", "ecowas", "sadc", "au"],
                },
            },
            "required": ["country"],
        },
        category="compliance",
        countries=["africa"],
        permissions=["compliance:read"],
        rate_limit=30,
    ),
    AfricanMCPTool(
        name="africa_kyc_requirements",
        description="Get KYC (Know Your Customer) requirements for an African country",
        parameters={
            "type": "object",
            "properties": {
                "country": {
                    "type": "string",
                    "description": "ISO country code",
                    "enum": ["KE", "NG", "GH", "ZA", "UG", "TZ", "RW", "ET", "EG", "MA", "SN", "CI"],
                },
                "customer_type": {
                    "type": "string",
                    "description": "Customer type",
                    "enum": ["individual", "business", "ngo", "government"],
                    "default": "individual",
                },
            },
            "required": ["country"],
        },
        category="compliance",
        countries=["africa"],
        permissions=["compliance:read"],
        rate_limit=30,
    ),
]

# Payment Rail Status Tools
PAYMENT_RAIL_TOOLS = [
    AfricanMCPTool(
        name="africa_payment_rail_status",
        description="Check status of payment rails in African countries",
        parameters={
            "type": "object",
            "properties": {
                "country": {
                    "type": "string",
                    "description": "ISO country code",
                    "enum": ["KE", "NG", "GH", "ZA", "UG", "TZ", "RW", "ET", "EG", "MA", "SN", "CI"],
                },
                "rail_type": {
                    "type": "string",
                    "description": "Payment rail type",
                    "enum": ["mobile_money", "bank_transfer", "card", "ussd", "qr_code", "instant_payment"],
                    "default": "mobile_money",
                },
            },
            "required": ["country"],
        },
        category="payment_rail",
        countries=["africa"],
        permissions=["payment_rail:read"],
        rate_limit=100,
    ),
]

# Merchant/Business Lookup Tools
MERCHANT_TOOLS = [
    AfricanMCPTool(
        name="africa_merchant_lookup",
        description="Look up merchant/business registration information",
        parameters={
            "type": "object",
            "properties": {
                "country": {
                    "type": "string",
                    "description": "ISO country code",
                    "enum": ["KE", "NG", "GH", "ZA", "UG", "TZ", "RW"],
                },
                "identifier": {
                    "type": "string",
                    "description": "Business registration number, tax ID, or merchant ID",
                },
                "identifier_type": {
                    "type": "string",
                    "description": "Type of identifier",
                    "enum": ["registration_number", "tax_id", "merchant_id", "license_number"],
                    "default": "registration_number",
                },
            },
            "required": ["country", "identifier"],
        },
        category="merchant",
        countries=["KE", "NG", "GH", "ZA", "UG", "TZ", "RW"],
        permissions=["merchant:read"],
        rate_limit=50,
    ),
]

# Bank/Financial Institution Tools
BANK_TOOLS = [
    AfricanMCPTool(
        name="africa_bank_lookup",
        description="Look up bank information by SWIFT/BIC or local code",
        parameters={
            "type": "object",
            "properties": {
                "country": {
                    "type": "string",
                    "description": "ISO country code",
                    "enum": ["KE", "NG", "GH", "ZA", "UG", "TZ", "RW", "ET", "EG", "MA"],
                },
                "identifier": {
                    "type": "string",
                    "description": "SWIFT/BIC code, bank code, or bank name",
                },
            },
            "required": ["country", "identifier"],
        },
        category="bank",
        countries=["africa"],
        permissions=["bank:read"],
        rate_limit=50,
    ),
]

# Exchange Rate / Fee Calculation Tools
FEE_TOOLS = [
    AfricanMCPTool(
        name="africa_fee_calculator",
        description="Calculate transaction fees for African payment methods",
        parameters={
            "type": "object",
            "properties": {
                "country": {
                    "type": "string",
                    "description": "ISO country code",
                    "enum": ["KE", "NG", "GH", "ZA", "UG", "TZ", "RW", "ET", "EG", "MA", "SN", "CI"],
                },
                "payment_method": {
                    "type": "string",
                    "description": "Payment method",
                    "enum": ["mobile_money", "bank_transfer", "card", "ussd", "cash"],
                },
                "amount": {
                    "type": "number",
                    "description": "Transaction amount",
                },
                "currency": {
                    "type": "string",
                    "description": "Currency code",
                },
                "transaction_type": {
                    "type": "string",
                    "description": "Transaction type",
                    "enum": ["peer_to_peer", "merchant_payment", "bill_payment", "cash_in", "cash_out", "cross_border"],
                    "default": "peer_to_peer",
                },
            },
            "required": ["country", "payment_method", "amount", "currency"],
        },
        category="fees",
        countries=["africa"],
        permissions=["fees:calculate"],
        rate_limit=200,
    ),
]

# Bank Holidays / Business Days Tools
CALENDAR_TOOLS = [
    AfricanMCPTool(
        name="africa_bank_holidays",
        description="Get bank holidays for an African country",
        parameters={
            "type": "object",
            "properties": {
                "country": {
                    "type": "string",
                    "description": "ISO country code",
                    "enum": ["KE", "NG", "GH", "ZA", "UG", "TZ", "RW", "ET", "EG", "MA", "SN", "CI"],
                },
                "year": {
                    "type": "integer",
                    "description": "Year (default: current year)",
                },
            },
            "required": ["country"],
        },
        category="calendar",
        countries=["africa"],
        permissions=["calendar:read"],
        rate_limit=20,
    ),
]

# Sanctions / Watchlist Screening
SANCTIONS_TOOLS = [
    AfricanMCPTool(
        name="africa_sanctions_screen",
        description="Screen entities against African and international sanctions lists",
        parameters={
            "type": "object",
            "properties": {
                "entity_name": {
                    "type": "string",
                    "description": "Name of individual or entity to screen",
                },
                "country": {
                    "type": "string",
                    "description": "Country of operation (optional)",
                },
                "lists": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Sanctions lists to check",
                    "enum": ["un", "eu", "us_ofac", "uk", "au", "african_union", "ecowas", "sadc"],
                    "default": ["un", "eu", "us_ofac", "uk", "au"],
                },
            },
            "required": ["entity_name"],
        },
        category="sanctions",
        countries=["africa"],
        permissions=["sanctions:screen"],
        rate_limit=30,
    ),
]

# All African MCP Tools
ALL_AFRICAN_MCP_TOOLS = (
    MOBILE_MONEY_TOOLS +
    CURRENCY_TOOLS +
    COMPLIANCE_TOOLS +
    PAYMENT_RAIL_TOOLS +
    MERCHANT_TOOLS +
    BANK_TOOLS +
    FEE_TOOLS +
    CALENDAR_TOOLS +
    SANCTIONS_TOOLS
)

# Tool categories
MCP_TOOL_CATEGORIES = {
    "mobile_money": "Mobile money operations and validation",
    "currency": "Currency conversion and exchange rates",
    "compliance": "Regulatory compliance checking",
    "payment_rail": "Payment rail status monitoring",
    "merchant": "Merchant and business lookup",
    "bank": "Bank and financial institution lookup",
    "fees": "Transaction fee calculation",
    "calendar": "Bank holidays and business days",
    "sanctions": "Sanctions and watchlist screening",
}


def get_tools_by_category(category: str) -> List[AfricanMCPTool]:
    """Get all tools for a specific category."""
    return [t for t in ALL_AFRICAN_MCP_TOOLS if t.category == category]


def get_tools_by_country(country: str) -> List[AfricanMCPTool]:
    """Get all tools available for a specific country."""
    return [t for t in ALL_AFRICAN_MCP_TOOLS if "africa" in t.countries or country.upper() in [c.upper() for c in t.countries]]


def get_all_tool_definitions() -> List[Dict]:
    """Get all tool definitions in MCP format."""
    return [
        {
            "name": tool.name,
            "description": tool.description,
            "inputSchema": tool.parameters,
        }
        for tool in ALL_AFRICAN_MCP_TOOLS
    ]


def get_tools_for_mcp_server() -> Dict[str, List[Dict]]:
    """Get tools organized by category for MCP server registration."""
    categorized = {}
    for category in MCP_TOOL_CATEGORIES:
        tools = get_tools_by_category(category)
        if tools:
            categorized[category] = [
                {
                    "name": tool.name,
                    "description": tool.description,
                    "inputSchema": tool.parameters,
                }
                for tool in tools
            ]
    return categorized