#aderinre james adebayo
#mid-term practical exam
#question 1

#Declare two constants to hold the discount rate and the tax rate
print("Hello traveller, welcome to the comet cruiser trading post!")
print("Since you're a newcomer you get 5% off your total! \n")

#Creata a function to format money
#This function accepts a float value and returns a string formatted with two decimal places

def main():
    items ={
        1: ("Nuclear fuel", 6.67),
        2: ("Astro Dry Meals", 18.33),
        3: ("system Repair Kit", 87.44),
        4: ("Space Ship Window Washer Fluid", 13.99),
        5: ("Astro Mineral Water", 5.66),
    }

    subtotal = menu(items)

    tax = 0.18
    discount = 0.05

    discounted = subtotal * discount
    total_after_discount = subtotal - discount
    tax_calculation = total_after_discount * tax
    ground_total = subtotal + tax_calculation
    print(f"Your total before discount and tax is ${subtotal:.2f}")
    print(f"You saved ${discounted:.2f} with that 5% discount")
    print(f"Tax comes up to ${tax_calculation:.2f}")
    print(f"And your Ground total is ${ground_total:.2f}")

#
def menu(item):
    subtotal = 0
    selection = 0

    while selection != 6:
        print("What would you like?")
        for key, value in item.items():
            print(f"{key}) {value[0]} - ${value[1]:.2f}")
        print("6) calculate total")
        print(f"That'll cost you ${subtotal:.2f}")

        try:
            selection = int(input("Enter an option: "))

#using 6 instead of 0 because i think it is colliding with the number of time it's suppose to do a repetition
            if selection == 6:
                print("Alright, let me calculate your total!\n")
                break
            elif selection in item:
                number = int(input(f"how many would you like:"))
                item_name, item_price = item[selection]
                print(f"Adding {item_name}\n...")
                subtotal += (item_price * number)
            else:
                print("I don't sell that ...")
        except ValueError:
                print("I don't sell that ...")

    return subtotal

def tax(price):
    Tax_rate = 0.18
    return price * Tax_rate
def discount(price):
    discount = 0.05
    return price * discount

if __name__ == "__main__":
    main()
