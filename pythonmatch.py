#Use the underscore character _ as the last case value if you want a code block to execute when there are not other matches:
day1=5
match day1:
    case 3:
        print(3)
    case 99:
        print(99)
    case 5 | 6 | 9:
        print("many case")
    case _:
        print("No case")


month = 5
day = 4
match day:
  case 4 if month == 5:
    print("A weekday in April")
  case 1 | 2 | 3 | 4 | 5 if month == 6:
    print("A weekday in May")
  case _:
    print("No match")
