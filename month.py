def format_date(a:str) -> str:
    a = a.split()
    res = []
    res.append(a[0])
    res.append(".")
    if a[1] == "january":
        res.append("01")
    elif a[1] == "february":
        res.append("02")
    elif a[1] == "march":
        res.append("03")
    elif a[1] == "april":
        res.append("04")
    elif a[1] == "may":
        res.append("05")
    elif a[1] == "june":
        res.append("06")
    elif a[1] == "july":
        res.append("07")
    elif a[1] == "august":
        res.append("08")
    elif a[1] == "september":
        res.append("09")
    elif a[1] == "october":
        res.append("10")
    elif a[1] == "november":
        res.append("11")
    elif a[1] == "december":
        res.append("12")
    res.append(".")
    res.append(str(int(a[2])%100).zfill(2))
    result = ""
    for x in res:
        result += x
    return result
if name == "main":
    print(format_date("12 january 2020"))
