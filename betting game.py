max_lines = 4
min_bet = 1
max_bet = 100

def deposit():
    while  True:
        amount = input("what would you like to deposit? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("amount must be greater than 0.")
                
        else:
            print("Enter the number.")
    return amount    

def get_number_of_lines():
    while  True:
        lines= input("Enter the number of lines to bet(1-3) ")
        if lines.isdigit():
            lines = int(lines)
            if lines <= max_lines :
                break
            else:
                print("maximum lines must be 3.")
                
        else:
            print("Enter the number.")
    return lines
def get_bet():
    while  True:
        amount = input("what would you like to bet on each line? $")
        if amount.isdigit():
            amount = int(amount)
            if min_bet <= amount  <= max_bet:
                break
            else:
                print(f"amount must be between {min_bet} - {max_bet}.")
                
        else:
            print("Enter the number.")
    



def main():
    deposit()  
    lines = get_number_of_lines()
    bet = get_bet()
    print(f"you are betting ${bet} on {lines} lines.total bet is equal to: ${total_bet}")
    total_bet = bet * lines


main()