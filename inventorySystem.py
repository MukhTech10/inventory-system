import mysql.connector

inventory_db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database='inventory_db',
    port=3306

)

if inventory_db.is_connected():
    print('Connection successfull')

cursor = inventory_db.cursor()

def AddProducts(name, category, quantity, price):
    sql = 'INSERT INTO products (product_name, product_category, quantity, price) VALUES (%s, %s, %s, %s)'
    values = (name, category, quantity, price)
    cursor.execute(sql, values)
    inventory_db.commit()
    print('Product added successfully')

def view_inventory():
    cursor.execute('SELECT * FROM products')
    inventory = cursor.fetchall()
    if inventory:
        for products in inventory:
            print(products)

    else:
        print('There are no products in this inventory')

def delete_product(ProductID):
    sql = "DELETE FROM products WHERE product_id = %s"
    cursor.execute(sql, (ProductID,))
    inventory_db.commit()
    print("You have successfully deleted this product from this database")

while True:
        print("\n --- INVENTORY MANAGEMENT SYSTEM --- ")
        print("1. Add product")
        print("2. View inventory")
        print("3. Delete product")
        print("4. Exit")

        choice = input("User pick a service: ")

        if choice == "1":
            Pname = input("Product Name: ")
            Pcat = input("Product category: ")
            Quantity = int(input('Quantity of product: '))
            price = float(input("Product price: "))
            AddProducts(Pname, Pcat, Quantity, price)

        elif choice == "2":
            view_inventory()

        elif choice == "3":
            PID = int(input("Enter product ID: "))
            delete_product(PID)

        elif choice == "4":
            print("closing.....")
            inventory_db.close()
            print("Connection closed")
            break

        else:
            print("Invalid choice")