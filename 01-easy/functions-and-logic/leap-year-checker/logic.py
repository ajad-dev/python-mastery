def is_leap_year(year : int) -> bool:

    status = False

    if year % 4 == 0:
        status =  True
        if year % 100 == 0:
            status = False
            if year % 400 == 0:
                status = True

    return status


# def is_leap_year(year: int) -> bool:
#     # It is a leap year IF:
#     # (It divides by 4 AND does NOT divide by 100) OR (It divides by 400)
#
#     return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)