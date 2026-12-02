import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    
    g_x = 0
    h_x = 0

    for i in range(len(g_coeffs)):
        power = len(g_coeffs) - 1 - i

        g_x += g_coeffs[i] * x**power
    
    for i in range(len(h_coeffs)):
        power = len(h_coeffs) - 1 - i
        h_x += h_coeffs[i] * x**power
    
    g_prime_x = 0

    for i in range(len(g_coeffs)):
        power = len(g_coeffs) - 1 - i
        if power == 0 :
            continue
        g_prime_x += g_coeffs[i] * power * x**(power - 1)

    h_prime_x = 0

    for i in range(len(h_coeffs)):
        power = len(h_coeffs) - 1 - i

        if power == 0 :
            continue
        h_prime_x += h_coeffs[i] * power * x**(power - 1)

    result = (g_prime_x * h_x - g_x * h_prime_x) / h_x**2
    return result
    