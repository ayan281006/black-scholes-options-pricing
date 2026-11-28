
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

# Black-Scholes Function
def blackScholes(r, S, K, T, sigma, option_type):

    d1 = (np.log(S/K) + (r + sigma**2/2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)

    if option_type == "C":
        price = S*norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)

    elif option_type == "P":
        price = K*np.exp(-r*T)*norm.cdf(-d2) - S*norm.cdf(-d1)

    return price


# User Inputs
print("===== BLACK SCHOLES CALCULATOR =====")

r = float(input("Risk-free rate (e.g. 0.065): "))
S = float(input("Spot price: "))
K = float(input("Strike price: "))
days = int(input("Days to expiry: "))

T = days / 365

option_type = input("Option type (C/P): ").upper()

print("\n1. Volatility Given")
print("2. Market Premium Given")

choice = int(input("Choose option (1/2): "))


# CASE 1: Volatility Given
if choice == 1:

    sigma = float(input("Enter volatility (e.g. 0.20): "))

    price = blackScholes(r, S, K, T, sigma, option_type)

    print("\n===== RESULTS =====")
    print("Theoretical Option Price:", round(price, 2))


# CASE 2: Market Premium Given
elif choice == 2:

    market_price = float(input("Enter market premium: "))

    def objective(sigma):
        return blackScholes(r, S, K, T, sigma, option_type) - market_price

    try:
        iv = brentq(objective, 0.0001, 5)

        print("\n===== RESULTS =====")
        print("Market Premium:", market_price)
        print("Implied Volatility:", round(iv * 100, 2), "%")
        print("Theoretical Price:", round(
            blackScholes(r, S, K, T, iv, option_type), 2
        ))

    except ValueError:
        print("No valid implied volatility found for these inputs.")

else:
    print("Invalid choice!")
