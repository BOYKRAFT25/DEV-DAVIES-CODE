


problem = input("Gooday, how may i help you?\n")

response = input("Has he encountered such issue in the past (yes or no)?\n")

match response.lower():
    case "yes":
        print("Endeavour to conduct more reasearch on your problem, do have a wonderful day.")
    case "no":
        print("Well, you have it now.")
    case _:
        print("Invalid response")