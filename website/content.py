"""Editable site content.

Change copy, leadership profiles, contact details, and financial figures here.
Monetary values stay empty until verified numbers are supplied. Do not add
people, biographies, history, or statistics that have not been confirmed.

Financial values:
- Set "value" to a number to publish it, or leave None to show "To Be Announced".
- Set "currency" to "USD" or "MXN" on monetary indicators.
- Net worth, gross asset value, portfolio value, and transaction volume are
  separate fields. Do not copy one figure into another.
"""

COMPANY = {
    "name": "Grupo Lacaliar",
    "country": "Mexico",
    "location": "Mexico",
    "industry": "Real Estate",
    "business_type": "Real Estate Investment & Asset Management",
    "summary": (
        "Grupo Lacaliar is a Mexico-based company dedicated to real estate "
        "investment and asset management, focused on residential and commercial property."
    ),
    "footer_summary": (
        "A Mexico-based real estate investment and asset management company "
        "focused on residential and commercial property."
    ),
}

NAV = [
    {"id": "company", "label": "Company", "href_name": "company"},
    {"id": "leadership", "label": "Leadership", "href_name": "leadership"},
    {"id": "business", "label": "Business", "href_name": "business"},
    {"id": "approach", "label": "Approach", "href_name": "approach"},
    {"id": "contact", "label": "Contact", "href_name": "contact"},
]

# Photography is generic architectural imagery, not company-owned property.
IMAGES = {
    "hero": {
        "src": "images/hero.webp",
        "src_small": "images/hero-960.webp",
        "width": 1920,
        "height": 1080,
        "alt": "Glass office tower photographed from street level",
    },
    "residence": {
        "src": "images/residence.webp",
        "width": 1200,
        "height": 1500,
        "alt": "Modern residential facade with a covered entrance",
    },
    "commercial": {
        "src": "images/commercial.webp",
        "width": 1600,
        "height": 1000,
        "alt": "Glass-walled corridor in a commercial office",
    },
    "interior": {
        "src": "images/interior.webp",
        "width": 1200,
        "height": 1500,
        "alt": "Open-plan residential interior with a living area and kitchen",
    },
    "elevation": {
        "src": "images/elevation.webp",
        "width": 1600,
        "height": 1066,
        "alt": "Apartment building elevation with repeating balconies",
    },
    "facade": {
        "src": "images/facade.webp",
        "width": 1600,
        "height": 1000,
        "alt": "Concrete and glass architectural facade",
    },
}

OVERVIEW = {
    "heading": "About Grupo Lacaliar",
    "intro": (
        "Grupo Lacaliar is a Mexico-based real estate investment and asset "
        "management organization. The firm acquires, sells, invests in, and "
        "manages residential and commercial property, with the purpose of "
        "creating long-term value in the assets under its care."
    ),
    "philosophy_title": "Business philosophy",
    "philosophy": (
        "Real estate is treated as a long-term asset. Decisions to buy, sell, "
        "invest, or manage are weighed for the quality of the property and for "
        "the role it can play in the portfolio over time."
    ),
    "approach_title": "Investment approach",
    "approach": (
        "The firm considers residential and commercial property for acquisition, "
        "sale, and investment. An opportunity is reviewed for how it fits the "
        "portfolio and how it can be looked after. Target returns, preferred "
        "cities, and transaction sizes are not published until they are formally set."
    ),
    "activities_title": "Core business activities",
    "activities": [
        "Residential property acquisition and sales.",
        "Commercial property acquisition and sales.",
        "Real estate investment.",
        "Property asset management.",
        "Real estate portfolio management.",
    ],
    "headquarters_title": "Company headquarters",
    "headquarters": (
        "Grupo Lacaliar is based in Mexico. The street address shown on the "
        "contact page is a temporary sample and must be verified before it is "
        "treated as the published headquarters."
    ),
}

# value: None displays "To Be Announced". Replace None with a confirmed number only.
# kind "money" requires currency "USD" or "MXN". kind "count" is not a currency amount.
FINANCIAL_INDICATORS = [
    {
        "id": "net_worth",
        "label": "Estimated Company Net Worth",
        "description": (
            "Equity value attributable to the company after obligations. "
            "This is not gross asset value and it is not a formal valuation."
        ),
        "value": None,
        "currency": "USD",
        "kind": "money",
    },
    {
        "id": "total_asset_value",
        "label": "Total Asset Value",
        "description": (
            "Gross value of assets associated with the company, before netting "
            "liabilities. Distinct from company net worth."
        ),
        "value": None,
        "currency": "USD",
        "kind": "money",
    },
    {
        "id": "portfolio_value",
        "label": "Real Estate Portfolio Value",
        "description": (
            "Value of the residential and commercial property portfolio. "
            "A property figure, not a valuation of the company."
        ),
        "value": None,
        "currency": "USD",
        "kind": "money",
    },
    {
        "id": "properties",
        "label": "Total Properties Owned or Managed",
        "description": "Count of properties owned or under management. Not a monetary amount.",
        "value": None,
        "currency": None,
        "kind": "count",
    },
    {
        "id": "investment_portfolio",
        "label": "Investment Portfolio",
        "description": (
            "Value of the investment portfolio. Separate from estimated net worth "
            "and from gross asset value."
        ),
        "value": None,
        "currency": "USD",
        "kind": "money",
    },
    {
        "id": "transaction_volume",
        "label": "Annual Transaction Volume",
        "description": (
            "Value of acquisitions and sales across a reporting year. "
            "A measure of activity, not a balance-sheet total."
        ),
        "value": None,
        "currency": "USD",
        "kind": "money",
    },
]

FINANCIAL_DISTINCTIONS = [
    {
        "title": "Net worth",
        "body": "Estimated company net worth is an equity figure. It is what remains after obligations, once a verified number is available.",
    },
    {
        "title": "Gross asset value",
        "body": "Total asset value is a gross figure. It is not net worth, and it is not a valuation opinion on the company.",
    },
    {
        "title": "No valuation published",
        "body": "This site does not state a company valuation. Portfolio value and transaction volume are separate measures and are not substitutes for one.",
    },
]

OWNER = {
    "id": "owner",
    "name": "José Guadalupe Marty Martínez",
    "designation": "Owner, Grupo Lacaliar",
    "role": "Owner",
    "statement_approved": False,
    "notice": (
        "Placeholder text. A full biography and personal statement will replace "
        "it when an approved version is provided. Qualifications, prior roles, "
        "and distinctions are omitted until they are confirmed."
    ),
    "paragraphs": [
        (
            "He directs the firm’s real estate investment and asset management "
            "work in Mexico, across residential and commercial property."
        ),
        (
            "Decisions on acquisition, sale, investment, and management are "
            "made with the asset in mind, and with the place that asset holds "
            "in the portfolio over time."
        ),
        (
            "The firm invests in residential and commercial real estate and "
            "manages those assets with a long view of value."
        ),
        (
            "The work is the point of this profile. It does not set out a "
            "career history, prior roles, or qualifications."
        ),
    ],
}

# Messages are editable. Leave name as None until a real person is confirmed.
# The homepage cards use `card` only: a label and a short note, with no name.
# statement_approved False keeps the pending label on the leadership page.
MESSAGES = [
    {
        "id": "owner-message",
        "heading": "Owner's Message",
        "card": (
            "We invest in residential and commercial property in Mexico and hold "
            "those assets for lasting value. Acquisition, sale, investment, and "
            "management are one practice."
        ),
        "name": "José Guadalupe Marty Martínez",
        "designation": "Owner, Grupo Lacaliar",
        "role": "Owner",
        "statement_approved": False,
        "notice": "Placeholder. This is not an approved personal statement.",
        "paragraphs": [
            (
                "The firm’s position is a focus on real estate investment and "
                "asset management for residential and commercial property in "
                "Mexico, with attention to long-term value."
            ),
            (
                "Partners and investors will find that position in the work "
                "itself: what is acquired, how it is held, and how it is looked after."
            ),
        ],
    },
    {
        "id": "director-message",
        "heading": "Director's Message",
        "card": (
            "Each decision is weighed against the portfolio, not against a single "
            "transaction. The aim is a clear direction for what the firm buys, "
            "holds, and sells."
        ),
        "name": None,
        "designation": "Director",
        "role": "Director",
        "statement_approved": False,
        "notice": (
            "No director is named here. Name, designation, and statement "
            "will be added when they are confirmed."
        ),
        "paragraphs": [
            (
                "The director’s message will cover strategic direction, business "
                "objectives, and the company’s view of growth. Nothing is published "
                "as that message until a named director and an approved text are in place."
            ),
            (
                "The objectives already stated for the firm are to acquire, sell, "
                "invest in, and manage residential and commercial real estate assets."
            ),
        ],
    },
    {
        "id": "management-message",
        "heading": "Management's Message",
        "card": (
            "Property under the firm’s care stays in view after it is acquired. "
            "Oversight and coordination are how each asset keeps its place in "
            "the portfolio."
        ),
        "name": None,
        "designation": "Management",
        "role": "Management",
        "statement_approved": False,
        "notice": (
            "No management personnel are named here. Names and statements "
            "will be added when they are confirmed."
        ),
        "paragraphs": [
            (
                "The management message will describe how the firm approaches "
                "operations, asset management, and relationships with clients "
                "and partners. It is withheld until the people and the wording are confirmed."
            ),
            (
                "Asset management, as the company describes it today, is the ongoing "
                "oversight of property so that each asset can keep its place in the portfolio."
            ),
        ],
    },
]

SERVICES = [
    {
        "id": "residential",
        "title": "Residential Real Estate",
        "summary": (
            "Acquisition, sale, investment, and management of residential property "
            "as part of the firm’s asset base."
        ),
        "image": "residence",
        "icon": "residential",
        "points": [
            {
                "title": "Residential property acquisition",
                "body": "Residential property is acquired when it fits the firm’s investment and portfolio plans.",
            },
            {
                "title": "Residential property sales",
                "body": "Residential assets may be sold when a sale is the right step for the portfolio.",
            },
            {
                "title": "Investment opportunities",
                "body": "Residential property is reviewed as a medium for investment and discussed directly with the relevant parties.",
            },
            {
                "title": "Asset management",
                "body": "Residential assets under the firm’s care are managed for their condition, their role, and their long-term value.",
            },
        ],
    },
    {
        "id": "commercial",
        "title": "Commercial Real Estate",
        "summary": (
            "Acquisition, sale, investment, and portfolio management of commercial property."
        ),
        "image": "commercial",
        "icon": "commercial",
        "points": [
            {
                "title": "Commercial property acquisition",
                "body": "Commercial property is acquired as an investment asset, considered for its place in the portfolio.",
            },
            {
                "title": "Commercial property sales",
                "body": "Commercial assets may be sold as part of active portfolio management.",
            },
            {
                "title": "Commercial asset investments",
                "body": "The firm invests in commercial property alongside its residential activity.",
            },
            {
                "title": "Portfolio management",
                "body": "Commercial holdings are followed as part of the wider real estate portfolio.",
            },
        ],
    },
    {
        "id": "asset-management",
        "title": "Property Asset Management",
        "summary": (
            "Oversight of property assets so that condition, performance, and long-term value stay in view."
        ),
        "image": "interior",
        "icon": "management",
        "points": [
            {
                "title": "Property portfolio oversight",
                "body": "Assets under management are kept in view as a portfolio, not only as individual transactions.",
            },
            {
                "title": "Asset performance monitoring",
                "body": "The firm follows how assets are performing against the purpose set for them. Performance figures are not published here.",
            },
            {
                "title": "Property management coordination",
                "body": "Day-to-day property management is coordinated so that ownership and operations stay aligned.",
            },
            {
                "title": "Long-term asset value optimization",
                "body": "Management is aimed at protecting and improving asset value over time. Results are not stated until they are verified.",
            },
        ],
    },
    {
        "id": "investment",
        "title": "Real Estate Investment",
        "summary": (
            "A practice of strategy, acquisition, portfolio building, and the evaluation of opportunities."
        ),
        "image": "elevation",
        "icon": "investment",
        "points": [
            {
                "title": "Investment strategy",
                "body": "Strategy is the choice of which residential and commercial assets belong in the portfolio, and for how long.",
            },
            {
                "title": "Asset acquisition",
                "body": "Acquisition is how selected property enters the portfolio.",
            },
            {
                "title": "Portfolio development",
                "body": "The portfolio takes shape over time through acquisition, holding, and sale of real estate assets.",
            },
            {
                "title": "Investment opportunity evaluation",
                "body": "Opportunities are evaluated for fit with the portfolio and for the firm’s ability to manage the asset.",
            },
        ],
    },
]

APPROACH = {
    "heading": "Creating Value Through Real Estate",
    "intro": (
        "Grupo Lacaliar’s work follows a small number of disciplines: choosing "
        "assets with care, managing them responsibly, and holding a long view "
        "of residential and commercial property."
    ),
    "points": [
        {
            "number": "01",
            "title": "Strategic property acquisition",
            "body": "Property is acquired against a purpose in the portfolio, whether the asset is residential or commercial.",
        },
        {
            "number": "02",
            "title": "Responsible asset management",
            "body": "Assets under the firm’s care are looked after as an ongoing responsibility, not only at the moment of purchase or sale.",
        },
        {
            "number": "03",
            "title": "Residential and commercial investment",
            "body": "Investment covers both residential and commercial property, held as one practice rather than as separate businesses.",
        },
        {
            "number": "04",
            "title": "Long-term value creation",
            "body": "The aim is value that can be sustained in the asset. The firm does not publish performance claims on this site.",
        },
        {
            "number": "05",
            "title": "Professional management",
            "body": "Oversight, coordination, and portfolio discipline are the management standard the company describes for its assets.",
        },
    ],
}

REASONS = {
    "heading": "Why Grupo Lacaliar",
    "intro": (
        "The firm is organized around investment, asset management, and a "
        "long-term view of residential and commercial property."
    ),
    "points": [
        {
            "title": "Strategic Investment Focus",
            "body": "The work is concentrated on investing in real estate assets, including the decision to buy, hold, or sell.",
        },
        {
            "title": "Residential & Commercial Expertise",
            "body": "The practice covers residential and commercial property: acquisition, sale, investment, and management of both.",
        },
        {
            "title": "Asset Management Approach",
            "body": "Ownership is paired with management, so assets remain under active oversight after they are acquired.",
        },
        {
            "title": "Long-Term Perspective",
            "body": "The emphasis is on value that can last, rather than on transaction volume for its own sake.",
        },
        {
            "title": "Leadership-Driven Strategy",
            "body": "Strategy follows ownership: what the firm acquires, what it holds, and how those assets are managed over time.",
        },
    ],
}

CONTACT = {
    "heading": "Let's Build Opportunities Together",
    "intro": (
        "Write to Grupo Lacaliar about real estate investment, asset management, "
        "or a residential or commercial property matter."
    ),
    # Leave None until a verified address is ready to publish. Do not invent one.
    "email": None,
    "phone": None,
    "address": [
        "Av. Paseo de la Reforma 250",
        "Juárez, Cuauhtémoc",
        "06600 Ciudad de México, CDMX",
        "Mexico",
    ],
    "address_is_placeholder": True,
    "address_note": "This is a sample address and must be verified before publication.",
    "social": [],
}

PAGES = {
    "home": {
        "title": "Grupo Lacaliar | Real Estate Investment & Asset Management",
        "description": (
            "Grupo Lacaliar is a Mexico-based real estate investment and asset "
            "management company focused on residential and commercial property."
        ),
        "og_image": "images/hero.webp",
        "eyebrow": "Mexico",
        "heading": "Strategic Real Estate Investments. Lasting Value.",
        "lede": (
            "Grupo Lacaliar is dedicated to real estate investment and asset "
            "management, focusing on residential and commercial properties across Mexico."
        ),
    },
    "company": {
        "title": "About Grupo Lacaliar | Real Estate Investment",
        "description": (
            "About Grupo Lacaliar, a Mexico-based real estate investment and "
            "asset management company. Philosophy, approach, activities, and headquarters."
        ),
        "og_image": "images/interior.webp",
        "image": "interior",
        "eyebrow": "Company",
        "heading": "About Grupo Lacaliar",
        "lede": "A Mexico-based real estate investment and asset management organization.",
        "crumb": "Company",
    },
    "leadership": {
        "title": "Leadership & Vision | Grupo Lacaliar",
        "description": (
            "Leadership at Grupo Lacaliar: how ownership directs investment "
            "and asset management across residential and commercial property."
        ),
        "og_image": "images/interior.webp",
        "image": "interior",
        "eyebrow": "Leadership",
        "heading": "Leadership & Vision",
        "lede": "Ownership, direction, and the messages the firm will publish as they are approved.",
        "crumb": "Leadership",
    },
    "business": {
        "title": "Our Business & Services | Grupo Lacaliar",
        "description": (
            "Residential real estate, commercial real estate, property asset "
            "management, and real estate investment at Grupo Lacaliar."
        ),
        "og_image": "images/commercial.webp",
        "image": "commercial",
        "eyebrow": "Business",
        "heading": "Our Business & Services",
        "lede": (
            "Grupo Lacaliar buys, sells, invests in, and manages residential and "
            "commercial real estate assets. This site presents the firm. It does not list properties."
        ),
        "crumb": "Business",
    },
    "approach": {
        "title": "Our Approach | Grupo Lacaliar",
        "description": (
            "How Grupo Lacaliar approaches acquisition, asset management, "
            "residential and commercial investment, and long-term value."
        ),
        "og_image": "images/elevation.webp",
        "image": "elevation",
        "eyebrow": "Approach",
        "heading": "Creating Value Through Real Estate",
        "lede": "A long view of residential and commercial property, held and managed with care.",
        "crumb": "Approach",
    },
    "contact": {
        "title": "Contact Us | Grupo Lacaliar",
        "description": (
            "Contact Grupo Lacaliar about real estate investment and asset "
            "management in Mexico."
        ),
        "og_image": "images/facade.webp",
        "image": "facade",
        "eyebrow": "Contact",
        "heading": "Let's Build Opportunities Together",
        "lede": "Send a message to the team. Email and telephone will be published once they are confirmed.",
        "crumb": "Contact",
    },
    "privacy": {
        "title": "Privacy Policy | Grupo Lacaliar",
        "description": "How Grupo Lacaliar handles information submitted through this website.",
        "og_image": "images/hero.webp",
        "image": None,
        "eyebrow": "Legal",
        "heading": "Privacy Policy",
        "lede": "How messages sent through this website are handled.",
        "crumb": "Privacy Policy",
    },
}


def _format_number(value):
    if isinstance(value, float) and not value.is_integer():
        return f"{value:,.2f}"
    return f"{int(value):,}"


def currency_note():
    currencies = []
    for item in FINANCIAL_INDICATORS:
        if item["kind"] == "money" and item["currency"] not in currencies:
            currencies.append(item["currency"])
    if len(currencies) == 1:
        return f"Monetary indicators are denominated in {currencies[0]}."
    if currencies:
        listed = " and ".join(currencies)
        return f"Each monetary indicator is labeled with its currency ({listed})."
    return "Monetary indicators are labeled USD or MXN."


def present_financials():
    cards = []
    for item in FINANCIAL_INDICATORS:
        currency = item["currency"]
        if item["kind"] == "money" and currency not in {"USD", "MXN"}:
            raise ValueError(f"{item['id']} must use USD or MXN.")
        if item["value"] is None:
            figure = "To Be Announced"
            if item["kind"] == "count":
                meta = "Count — not a monetary amount"
            else:
                meta = f"Denominated in {currency}"
        elif item["kind"] == "count":
            figure = _format_number(item["value"])
            meta = "Count — not a monetary amount"
        else:
            figure = f"{currency} {_format_number(item['value'])}"
            meta = f"Denominated in {currency}"
        cards.append({**item, "figure": figure, "meta": meta})
    return cards


def display_name(person):
    return person["name"] or "To Be Announced"


def structured_data(absolute_url):
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "name": COMPANY["name"],
                "url": absolute_url,
                "description": COMPANY["summary"],
                "address": {
                    "@type": "PostalAddress",
                    "addressCountry": "MX",
                },
                "areaServed": {"@type": "Country", "name": "Mexico"},
            },
            {
                "@type": "WebSite",
                "name": COMPANY["name"],
                "url": absolute_url,
            },
        ],
    }


def person_structured_data():
    return {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": OWNER["name"],
        "jobTitle": OWNER["designation"],
        "worksFor": {"@type": "Organization", "name": COMPANY["name"]},
    }
