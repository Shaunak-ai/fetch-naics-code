"""Perplexity API client for company research queries."""

import requests


PERPLEXITY_API_URL = "https://api.perplexity.ai/chat/completions"


def query_perplexity(api_key: str, prompt: str, model: str = "sonar-pro") -> str:
    """Send a research query to the Perplexity API and return the response text.

    Args:
        api_key: Perplexity API key.
        prompt: The full prompt to send.
        model: Perplexity model to use (default: sonar-pro).

    Returns:
        The assistant's response text.

    Raises:
        requests.HTTPError: If the API returns a non-2xx status.
        RuntimeError: If the response structure is unexpected.
    """
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a senior business intelligence analyst specializing in "
                    "NAICS code classification, industry taxonomy, and competitive "
                    "intelligence. You provide precise, well-sourced research. "
                    "When data is not publicly available, you state so explicitly "
                    "and explain your inference methodology."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        "temperature": 0.1,
        "max_tokens": 4000,
    }

    response = requests.post(
        PERPLEXITY_API_URL, headers=headers, json=payload, timeout=120
    )
    response.raise_for_status()

    data = response.json()
    try:
        return data["choices"][0]["message"]["content"]
    except (KeyError, IndexError) as exc:
        raise RuntimeError(f"Unexpected API response structure: {data}") from exc
