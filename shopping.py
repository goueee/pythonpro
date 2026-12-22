
class Product:
    def __init__(self,product_id,name,price,quantity):
        self.product_id=product_id
        self.name=name
        self.price=price
        self.quantity=quantity


class ShoppingCart:
    def __init__(self):
        self.products=[]

    def add_product(self,product):
        self.products.append(product)
        print(product.name,"added to cart")

    def remove_product(self,product_id,quantity=None):
        for product in self.products:
            if product.product_id==product_id:
                if quantity is None or quantity>=product.quantity:
                    self.products.remove(product)
                    print(product.name,"removed from cart")
                else:
                    product.quantity-=quantity
                    print("Quantity reduced successfully")
                return
        print("Product not found")

    def total_value(self):
        return sum(p.price*p.quantity for p in self.products)

    def display_cart(self):
        if not self.products:
            print("Cart is empty")
            return
        for p in self.products:
            print("ID:",p.product_id,"Name:",p.name,"Price:",p.price,"Quantity:",p.quantity)
        print("Total Cart Value:",self.total_value())

    def __add__(self,other):
        new_cart=ShoppingCart()
        for p in self.products+other.products:
            new_cart.add_product(Product(p.product_id,p.name,p.price,p.quantity))
        return new_cart

    def __sub__(self,product_id):
        self.remove_product(product_id)
        return self

    def __len__(self):
        return len(self.products)

    def __gt__(self,other):
        return self.total_value()>other.total_value()


fruits={101:"Apple",102:"Banana",103:"Orange",104:"Grapes",105:"Mango",106:"Pineapple"}

def create_cart(cart):
    print("\nAvailable Fruits")
    for id,name in fruits.items():
        print(id,"-",name)

    n=int(input("\nEnter number of products: "))

    for i in range(n):
        product_id=int(input("\nEnter product ID: "))

        if product_id in fruits:
            name=fruits[product_id]
            price=float(input("Enter price: "))
            quantity=int(input("Enter quantity: "))
            cart.add_product(Product(product_id,name,price,quantity))
        else:
            print("Invalid product ID")


cart1=ShoppingCart()
cart2=ShoppingCart()

print("\nEnter Cart 1 Details")
create_cart(cart1)

print("\nEnter Cart 2 Details")
create_cart(cart2)

print("\nCart 1 Details:")
cart1.display_cart()

print("\nCart 2 Details:")
cart2.display_cart()

print("\nCombining Two Carts:")
cart3=cart1+cart2
cart3.display_cart()

print("\nRemove Product from Combined Cart")
product_id=int(input("Enter product ID to remove: "))
cart3=cart3-product_id
cart3.display_cart()

print("\nNumber of Products in Combined Cart:",len(cart3))

print("\nComparing Two Carts:")
if cart1>cart2:
    print("Cart 1 has greater value")
else:
    print("Cart 2 has greater or equal value")

print("\nReduce Product Quantity in Cart 1")
product_id=int(input("Enter product ID: "))
quantity=int(input("Enter quantity to reduce: "))
cart1.remove_product(product_id,quantity)
cart1.display_cart()
