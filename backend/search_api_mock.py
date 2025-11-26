import random

def bing_search_mock(query: str, count: int = 5):
    """Mocks a Bing search API call."""
    print(f"Mock search for: {query}")
    results = [
        {
            "name": f"Fire reported at {query}",
            "url": "https://example-news.com/fire-incident",
            "snippet": f"A small fire was reported at a commercial property located at {query}. No injuries were reported.",
        },
        {
            "name": f"Structural concerns for building at {query}",
            "url": "https://example-construction-weekly.com/structural-issues",
            "snippet": f"An article from 2 years ago mentions potential structural issues for the building at {query}.",
        },
        {
            "name": f"Local business reviews for {query}",
            "url": "https://example-reviews.com/local-business",
            "snippet": f"The coffee shop at {query} has excellent reviews.",
        },
        {
            "name": f"History of {query.split(',')[0]}",
            "url": "https://example-history.com/street-history",
            "snippet": f"The street where {query} is located has a rich history dating back to the 19th century.",
        },
        {
            "name": f"Zoning regulations for area including {query}",
            "url": "https://example-city-gov.com/zoning",
            "snippet": "The area is zoned for mixed commercial and residential use.",
        },
    ]
    return {"webPages": {"value": random.sample(results, k=min(count, len(results)))}}


