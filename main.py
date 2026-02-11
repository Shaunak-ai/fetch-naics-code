#!/usr/bin/env python3
"""NAICS Code Lookup Tool — fetch company intelligence using the Perplexity API."""

import os
import sys

from dotenv import load_dotenv

from perplexity_client import query_perplexity
from prompt_template import build_prompt


def get_api_key() -> str:
    """Load the Perplexity API key from environment or .env file."""
    load_dotenv()
    key = os.getenv("PERPLEXITY_API_KEY")
    if not key:
        print(
            "Error: PERPLEXITY_API_KEY not found.\n"
            "Set it as an environment variable or add it to a .env file.\n"
            "See .env.example for reference."
        )
        sys.exit(1)
    return key


def get_user_input() -> tuple[str, str]:
    """Prompt the user for company name and location."""
    print("=" * 60)
    print("  NAICS Code Lookup & Company Intelligence Tool")
    print("=" * 60)
    print()

    company_name = input("Company Name: ").strip()
    if not company_name:
        print("Error: Company name cannot be empty.")
        sys.exit(1)

    location = input("Location: ").strip()
    if not location:
        print("Error: Location cannot be empty.")
        sys.exit(1)

    return company_name, location


def main() -> None:
    """Run the NAICS code lookup tool."""
    api_key = get_api_key()
    company_name, location = get_user_input()

    print()
    print("-" * 60)
    print(f"Researching: {company_name} — {location}")
    print("Querying Perplexity API (this may take a moment)...")
    print("-" * 60)
    print()

    prompt = build_prompt(company_name, location)

    try:
        result = query_perplexity(api_key, prompt)
    except Exception as exc:
        print(f"Error querying Perplexity API: {exc}")
        sys.exit(1)

    print(result)
    print()
    print("=" * 60)

    # Optionally save to file
    save = input("Save output to file? (y/n): ").strip().lower()
    if save == "y":
        os.makedirs("output", exist_ok=True)
        safe_name = "".join(
            c if c.isalnum() or c in " -_" else "_" for c in company_name
        )
        filename = f"output/{safe_name}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Company: {company_name}\n")
            f.write(f"Location: {location}\n")
            f.write("=" * 60 + "\n\n")
            f.write(result)
            f.write("\n")
        print(f"Saved to {filename}")


if __name__ == "__main__":
    main()
