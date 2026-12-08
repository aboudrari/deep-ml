
def typical_person(salaries):
    # we sort the list first 
    salaries.sort()

    n = len(salaries)

    # We check if the lst is Even or Odd 
    if n % 2 == 0: # Even
        return (salaries[n // 2 - 1] + salaries[n // 2]) / 2
    else:          # Odd
        return salaries[n // 2]
