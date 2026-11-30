# tools.py
# Author: Kelly Lam

import database


class NailSupplyTools:
    """The tools the model might ask for. Every request is checked in run first."""

    def __init__(self, db_file):
        """Remember which database the tools read and write."""
        self.db_file = db_file

    def tool_list(self):
        """Return the tools the model may ask for. They are not called here."""
        return [
            self.look_up_order,
            self.check_product,
            self.request_pickup_change,
            self.check_request,
        ]

    def look_up_order(self, order_id):
        """Look up the status and pickup date of one special order.

        Args:
            order_id: The order ID, like S100.
        """
        for word in order_id.upper().split():
            order = database.find_order(self.db_file, word.strip("?.!,"))
            if order is not None:
                return (
                    f"Order {order['order_id']} is {order['status']}, "
                    f"pickup date {order['pickup_date']}."
                )
        return "No order with that ID was found. Order IDs look like S100."

    def check_product(self, name):
        """Check how many of one product are in stock, and its price.

        Args:
            name: The product name, like gel top coat.
        """
        for product_name in database.product_names(self.db_file):
            if product_name.lower() in name.lower():
                product = database.find_product(self.db_file, product_name)
                stock = product["stock"]
                price = product["price"]
                return (
                    f"We have {stock} of the {product_name} in stock, at ${price:.2f}."
                )
        return "That product was not found."

    def request_pickup_change(self, order_id, new_date):
        """Ask staff to change the pickup date on one order. Staff must approve it.

        Args:
            order_id: The order ID, like S100.
            new_date: The new pickup date, like 2026-12-02.
        """
        order_id = order_id.upper()
        order = database.find_order(self.db_file, order_id)
        if order is None:
            return "No order with that ID was found. Order IDs look like S100."
        if order["status"] == "picked up":
            return f"Order {order_id} was already picked up."
        number = database.add_change_request(self.db_file, order_id, new_date)
        return (
            f"Request {number} was sent to staff. The pickup date has not changed yet."
        )

    def check_request(self, number):
        """Check what staff decided about one pickup date change request.

        Args:
            number: The request number, like 3.
        """
        try:
            request = database.find_request(self.db_file, int(number))
        except ValueError:
            return "Request numbers look like 3."
        except OverflowError:
            return f"There is no request {number}."
        if request is None:
            return f"There is no request {number}."
        order_id = request["order_id"]
        if request["status"] == "waiting":
            return f"Request {number} for order {order_id} is waiting for staff."
        return f"Request {number} for order {order_id} was {request['status']}."

    def run(self, name, arguments, history):
        """Check one tool request. Run the tool only if every check passes."""
        if name == "look_up_order":
            order_id = self.clean(arguments, "order_id")
            if order_id == "":
                return "The order ID is missing. Ask the customer for it."
            if not self.customer_said(history, order_id):
                return "The customer has not given that order ID. Ask them for it."
            return self.look_up_order(order_id)
        if name == "check_product":
            product = self.clean(arguments, "name")
            if product == "":
                return "The product is missing. Ask the customer which product."
            return self.check_product(product)
        if name == "request_pickup_change":
            order_id = self.clean(arguments, "order_id")
            new_date = self.clean(arguments, "new_date")
            if order_id == "" or new_date == "":
                return "The order ID and the new date are both needed."
            if not self.customer_said(history, order_id):
                return "The customer has not given that order ID. Ask them for it."
            if not self.customer_said(history, new_date):
                return "The customer has not given that date. Ask them for it."
            return self.request_pickup_change(order_id, new_date)
        if name == "check_request":
            number = self.clean(arguments, "number")
            if number == "":
                return "The request number is missing. Ask the customer for it."
            if not self.customer_said(history, number):
                return (
                    "The customer has not given that request number. Ask them for it."
                )
            return self.check_request(number)
        return f"There is no tool named {name}."

    def clean(self, arguments, key):
        """Return one argument as text without extra spaces, or "" if it is missing."""
        return str(arguments.get(key, "")).strip()

    def words(self, text):
        """Return text in lower case as whole words, without ?.!,# around each word."""
        cleaned = []
        for word in text.lower().split():
            cleaned.append(word.strip("?.!,#"))
        return " " + " ".join(cleaned) + " "

    def customer_said(self, history, text):
        """Return True if the customer typed text as whole words."""
        wanted = self.words(text)
        for message in history:
            if message["role"] == "user" and wanted in self.words(message["content"]):
                return True
        return False
