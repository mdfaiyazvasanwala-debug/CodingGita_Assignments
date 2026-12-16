def calculate_total(m1,m2,m3):
    total = m1 + m2 + m3
    return total

def calculate_percentage(total):
    return (total/300)*100

def check_pass(m1,m2,m3):
    if (m1 > 33 and m2 > 33 and m3 > 33 ):
        return "Pass"
    else:
        return "Fail"