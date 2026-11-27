"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
The only variable you are allowed to use in the global scope is the basket below.
"""

basket = []


def add_to_basket(item: dict) -> list:
    basket.append(item)
    return basket

def generate_receipt(basket: list) -> str:
    receipt = [] # I make a list for my receipt
    counts = {}
    total = 0 # This is to calculate total

    if len(basket) == 0: # To make sure they have items in basket

        return 'Basket is empty'
    
    for item in basket: # To loop through on the items so they are placed in the dictionary
        name = item["name"]
        price = item["price"]

        key = (name, price) # I am creating a tuple

        if key in counts: # Checking if product exists
            counts[key] += 1 # Increases quantity
        else:
            counts[key] = 1


    for key, quantity in counts.items():
        name, price = key

        subtotal = price * quantity

    
        total += subtotal # relates to the addition of my receipt

        if price == 0:
            receipt.append(f"{name} x {quantity} - Free") # This is for cases that the item is free

        else:

            receipt.append(f"{name} x {quantity} - £{subtotal:.2f}") # Appending adds to my list

    receipt.append(f"Total: £{total:.2f}") # Gives me the total at the end

    return "\n".join(receipt) # If I have time I will come back and make this function much cleaner


if __name__ == "__main__":
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Milk",
        "price": 0.80
    })
    add_to_basket({
        "name": "Butter",
        "price": 1.20
    })
    print(generate_receipt(basket))

#####
#
# COPY YOUR CODE FROM LEVEL 1 ABOVE
#
#####


if __name__ == "__main__":
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Milk",
        "price": 0.80
    })
    add_to_basket({
        "name": "Butter",
        "price": 1.20
    })
    print(generate_receipt(basket))
