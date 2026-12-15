
import requests
from urllib.parse import quote


# 1. Addition
def add_numbers(a: float, b: float):
    """Add two numbers."""
    print("[TOOL CALLED] add_numbers")
    return a + b


# 2. Multiplication
def multiply_numbers(a: float, b: float):
    """Multiply two numbers."""
    print("[TOOL CALLED] multiply_numbers")
    return a * b


# 3. Subtraction
def subtract_numbers(a: float, b: float):
    """Subtract the second number from the first."""
    print("[TOOL CALLED] subtract_numbers")
    return a - b


# 4. Division
def divide_numbers(a: float, b: float):
    """Divide the first number by the second."""
    print("[TOOL CALLED] divide_numbers")

    if b == 0:
        return "Error: Cannot divide by zero."

    return a / b


# 5. External Country API
def get_country_info(country: str):
    """Get country information from countries.dev API."""

    print("[TOOL CALLED] get_country_info")

    url = "https://countries.dev/name/" + quote(country, safe="")

    try:
        response = requests.get(url, timeout=15)

        if response.status_code == 404:
            return f"Country '{country}' was not found."

        response.raise_for_status()

        data = response.json()

        if not isinstance(data, list) or not data:
            return "No country information found."

        # Find exact country match
        info = next(
            (
                item for item in data
                if item.get("name", "").casefold() == country.casefold()
            ),
            None
        )

        if info is None:
            matches = ", ".join(
                item.get("name", "") for item in data
            )
            return (
                f"No exact match for '{country}'. "
                f"Possible matches: {matches}"
            )

        name = info.get("name", country)
        capital = info.get("capital", "Not available")
        population = info.get("population", "Not available")
        region = info.get("region", "Not available")

        currencies = info.get("currencies", [])

        if currencies:
            currency = (
                f"{currencies[0].get('name', 'Unknown')} "
                f"({currencies[0].get('symbol', '')})"
            )
        else:
            currency = "Not available"

        if isinstance(population, int):
            population = f"{population:,}"

        return (
            f"Country: {name}\n"
            f"Capital: {capital}\n"
            f"Population: {population}\n"
            f"Region: {region}\n"
            f"Currency: {currency}"
        )

    except requests.exceptions.RequestException as e:
        return f"External API error: {e}"

    except (ValueError, KeyError, TypeError) as e:
        return f"Data processing error: {type(e).__name__}: {e}"


# Independent testing
if __name__ == "__main__":

    print("\n--- CALCULATOR TESTS ---")

    print("Addition:", add_numbers(100, 200))
    print("Multiplication:", multiply_numbers(10, 20))
    print("Subtraction:", subtract_numbers(50, 20))
    print("Division:", divide_numbers(100, 5))

    print("\n--- COUNTRY API TEST ---")
    print(get_country_info("India"))
