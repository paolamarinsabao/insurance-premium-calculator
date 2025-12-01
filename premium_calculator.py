import math
import random


def expected_aggregate_claims(num_policies: int, frequency: float, avg_severity: float) -> float:
    """
    Compute the expected total claims for a portfolio.

    num_policies: number of policies in the portfolio
    frequency: expected number of claims per policy (e.g., lambda for Poisson)
    avg_severity: expected claim size (average claim amount)
    """
    return num_policies * frequency * avg_severity


def gross_premium(expected_claims: float, safety_loading: float) -> float:
    """
    Compute the gross premium by adding a safety loading to the expected claims.

    safety_loading is given as a decimal (e.g., 0.3 for 30%).
    """
    return expected_claims * (1 + safety_loading)


def simulate_one_year(num_policies: int, frequency: float, avg_severity: float) -> float:
    """
    Simulate one year of total claims using:

    - Number of claims ~ Poisson(num_policies * frequency)
    - Claim sizes ~ Exponential with mean = avg_severity

    Returns the simulated aggregate claims for that year.
    """
    expected_claims_count = num_policies * frequency

    # Knuth's algorithm for Poisson
    L = math.exp(-expected_claims_count)
    k = 0
    p = 1.0
    while p > L:
        k += 1
        p *= random.random()
    num_claims = k - 1

    total = 0.0
    for _ in range(num_claims):
        # exponential with mean avg_severity -> scale = avg_severity
        u = random.random()
        claim_size = -avg_severity * math.log(1 - u)
        total += claim_size

    return total


def main():
    print("Insurance Premium Calculator")

    try:
        num_policies = int(input("Number of policies: "))
        frequency = float(input("Expected claims per policy (e.g., 0.1): "))
        avg_severity = float(input("Average claim size (e.g., 2000): "))
        safety_loading = float(input("Safety loading (e.g., 0.3 for 30%): "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    if num_policies <= 0 or frequency < 0 or avg_severity <= 0 or safety_loading < 0:
        print("Please enter positive values (frequency can be zero or positive).")
        return

    pure_premium = expected_aggregate_claims(num_policies, frequency, avg_severity)
    premium = gross_premium(pure_premium, safety_loading)

    print("\n--- Results (Deterministic) ---")
    print(f"Expected aggregate claims (pure premium): ${pure_premium:,.2f}")
    print(f"Gross premium with loading:              ${premium:,.2f}")

    # Optional simulation
    run_sim = input("\nRun a simple simulation for one year? (y/n): ").strip().lower()
    if run_sim == "y":
        simulated = simulate_one_year(num_policies, frequency, avg_severity)
        print(f"\nSimulated aggregate claims for one year: ${simulated:,.2f}")
        if simulated > premium:
            print("In this simulation, claims were higher than the premium.")
        else:
            print("In this simulation, premium was enough to cover the claims (or more).")


if __name__ == "__main__":
    main()
