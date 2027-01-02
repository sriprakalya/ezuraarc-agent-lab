
import json
from pathlib import Path


# Locate the services.json file from the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
SERVICES_FILE = PROJECT_ROOT / "data" / "services.json"


def search_services(query: str) -> list[dict]:
    """
    Search EzuraArc sample services using a keyword.

    Args:
        query: Keyword describing the service the user needs.

    Returns:
        A list of matching services.
    """

    if not query or not query.strip():
        return []

    with open(SERVICES_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    keyword = query.strip().lower()
    matching_services = []

    for service in data["services"]:
        searchable_text = (
            service["name"] + " " + service["description"]
        ).lower()

        if keyword in searchable_text:
            matching_services.append(service)

    return matching_services


if __name__ == "__main__":
    results = search_services("website")

    print("Search results:")
    for service in results:
        print(f"- {service['name']}: {service['description']}")



# SAMPLE pricing rates for the Day 3 exercise.
# These are fictional prices, not actual EzuraArc prices.

SERVICE_RATES = {
    "Business Website Development": {
        "minimum": 5000,
        "maximum": 10000
    },
    "E-commerce Website Development": {
        "minimum": 15000,
        "maximum": 30000
    },
    "Landing Page Development": {
        "minimum": 3000,
        "maximum": 6000
    },
    "Mobile App Development": {
        "minimum": 20000,
        "maximum": 40000
    }
}


def calc_quote(service: str, pages: int) -> dict:
    """
    Calculate a sample price range for a service.

    Args:
        service: Exact service name.
        pages: Number of pages.

    Returns:
        Dictionary containing the estimated price range.
    """

    if not isinstance(pages, int) or isinstance(pages, bool) or pages <= 0:
        return {"error": "Pages must be a positive integer."}

    if service not in SERVICE_RATES:
        return {"error": f"No sample pricing available for '{service}'."}

    rates = SERVICE_RATES[service]

    minimum_price = rates["minimum"] * pages
    maximum_price = rates["maximum"] * pages

    return {
        "service": service,
        "pages": pages,
        "minimum_price_inr": minimum_price,
        "maximum_price_inr": maximum_price,
        "notice": "SAMPLE estimate only. Not an actual EzuraArc quotation."
    }


if __name__ == "__main__":
    results = search_services("website")

    print("Search results:")
    for service in results:
        print(f"- {service['name']}")

    print("\nSample quotation:")
    quote = calc_quote("Business Website Development", 5)
    print(quote)
