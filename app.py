

product_price = 20
product_texture = "  smooth "
product_texture_upper = product_texture.upper()
disponibility = True
efficency = 0.8
damage = 0.2
if disponibility == True:
    print("Hello world")
    # f string is used to format the string and insert the variable value in the string
    print(f"Product price: ${product_price}")

    print(f"Product available")

    # to make the product texture in upper case we can use the upper() method
    print(f"Product texture: {product_texture_upper}")
    # to remove gaps with strip() function
    print(f"Product texture striped: {product_texture.strip()}")

    print(
        # to find the index of the word in the string we can use the find() method
        f"Find product texture in pruduct texture variable: {product_texture.find('smooth')}")

    # simple math calculation to find the product quality by substracting damage from efficenty
    print(f"Product efficency: {efficency}")
    print(f"Product damage: {damage}")

    print(f"Product quality is: {efficency - damage}")
else:

    print("product not available")
    print("""
          Please check back later for availability  \n contact our support team for more information.
          """)
