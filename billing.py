"""Модуль розрахунку рахунків (Data Coupling).

Кожна функція отримує лише ті прості дані, які їй потрібні,
і не залежить від глобального стану чи прапорців режиму.
"""


class CustomerProfile:
    """Модель клієнта. Функції розрахунку її не приймають –
    викликач передає лише потрібне поле (customer.city)."""

    def __init__(self, user_id, email, password_hash, city, loyalty_points):
        self.user_id = user_id
        self.email = email
        self.password_hash = password_hash
        self.city = city
        self.loyalty_points = loyalty_points


# Усунено Stamp Coupling: замість цілого CustomerProfile – лише місто і вага
def calculate_delivery_cost(city: str, weight_kg: float) -> float:
    if city == "Kyiv":
        base_rate = 80.0
    elif city == "Ivano-Frankivsk":
        base_rate = 50.0
    else:
        base_rate = 110.0
    return base_rate + (weight_kg * 15.0)


# Усунено Common Coupling: ставка податку – явний параметр (за замовчуванням 0.20)
# Усунено Control Coupling: замість прапорця режиму – дві окремі функції
def process_standard_invoice(amount: float, city: str, weight_kg: float, tax_rate: float = 0.20) -> dict:
    delivery = calculate_delivery_cost(city, weight_kg)
    total = (amount * (1 + tax_rate)) + delivery
    return {"status": "PROCESSED", "total": round(total, 2)}


def process_tax_exempt_invoice(amount: float, city: str, weight_kg: float) -> dict:
    total = amount + calculate_delivery_cost(city, weight_kg)
    return {"status": "TAX_EXEMPT", "total": round(total, 2)}
