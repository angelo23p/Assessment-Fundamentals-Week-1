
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

    total = 0 # This is to calculate total

    if len(basket) == 0: # To make sure they have items in basket

        return 'Basket is empty'
    
    for item in basket: # To loop through on the items so they are placed in the dictionary
        name = item["name"]
        price = item["price"]

        total += price # relates to the addition of my receipt

        if item['price'] == 0:
            receipt.append(f"{name} - Free") # This is for cases that the item is free

        else:

            receipt.append(f"{name} - £{price:.2f}") # Appending adds to my list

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
