def calculate_mortgage(principal: float, annual_rate: float, years: int) -> dict[str, float]:
    if principal <= 0:
        raise ValueError("principal must be positive")
    if annual_rate < 0:
        raise ValueError("annual_rate cannot be negative")
    if years <= 0:
        raise ValueError("years must be positive")

    months = years * 12
    monthly_rate = annual_rate / 100 / 12

    if monthly_rate == 0:
        monthly_payment = principal / months
    else:
        factor = (1 + monthly_rate) ** months
        monthly_payment = principal * (monthly_rate * factor) / (factor - 1)

    total_payment = monthly_payment * months
    overpayment = total_payment - principal

    return {
        "monthly_payment": round(monthly_payment, 2),
        "total_payment": round(total_payment, 2),
        "overpayment": round(overpayment, 2),
    }