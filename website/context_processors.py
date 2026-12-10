from .content import (
    APPROACH,
    COMPANY,
    CONTACT,
    FINANCIAL_DISTINCTIONS,
    IMAGES,
    MESSAGES,
    NAV,
    OVERVIEW,
    OWNER,
    PAGES,
    REASONS,
    SERVICES,
    currency_note,
    present_financials,
    structured_data,
)


def site(request):
    absolute = f"{request.scheme}://{request.get_host()}"
    return {
        "company": COMPANY,
        "nav": NAV,
        "contact": CONTACT,
        "images": IMAGES,
        "overview": OVERVIEW,
        "financials": present_financials(),
        "currency_note": currency_note(),
        "services": SERVICES,
        "approach": APPROACH,
        "reasons": REASONS,
        "messages_from_leadership": MESSAGES,
        "owner": OWNER,
        "distinctions": FINANCIAL_DISTINCTIONS,
        "pages": PAGES,
        "structured_data": structured_data(absolute + "/"),
    }
