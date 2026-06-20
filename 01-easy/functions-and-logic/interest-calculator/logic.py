def simple_interest(principal: float, annual_rate: int, years_of_investment: int) -> dict[str, float]:
    total_interest = principal * (annual_rate / 100) * years_of_investment
    final_amount = principal + total_interest

    return {"principal" : principal,
            "pure interest" : total_interest,
            "total amount" : final_amount}


def compound_interest(principal : float, annual_rate : float, years_of_investment : int, frequency_per_year : int) -> dict[str,float]:

    fractions_percentage = annual_rate / frequency_per_year
    total_slots = frequency_per_year * years_of_investment
    total_amount = principal

    while 0 < total_slots:

        total_amount = total_amount + (total_amount * fractions_percentage)
        total_slots -= 1

    return {"principal" : principal,
            "pure interest" : total_amount - principal,
            "total amount" : total_amount}