# Smart Delivery Management System
# OOP Assignment 01 + Assignment 02
# Simple Python version - easy to understand and explain

import copy


# 1) DeliveryAddress Class
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        if not city.strip() or not street.strip():
            raise ValueError("City and street cannot be empty.")

        self.city = city.strip()
        self.street = street.strip()
        self.building_number = building_number

    def get_full_address(self):
        return str(self.building_number) + " " + self.street + ", " + self.city


# 2) Parent Shipment Class
class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        if not tracking_code.strip():
            raise ValueError("Tracking code cannot be empty.")

        self.__tracking_code = tracking_code.strip()
        self.description = description
        self.weight = weight
        self.__delivery_fee = 0
        self.update_delivery_fee(delivery_fee)
        self.destination = destination

    @property
    def tracking_code(self):
        return self.__tracking_code

    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Description cannot be empty.")
        self.__description = value.strip()

    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        value = float(value)
        if value <= 0:
            raise ValueError("Weight must be greater than zero.")
        self.__weight = value

    @property
    def delivery_fee(self):
        return self.__delivery_fee

    @property
    def destination(self):
        return self.__destination

    @destination.setter
    def destination(self, value):
        if not isinstance(value, DeliveryAddress):
            raise TypeError("Destination must be a DeliveryAddress object.")
        self.__destination = value

    @property
    def estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    def update_delivery_fee(self, new_fee):
        new_fee = float(new_fee)
        if new_fee <= 0:
            raise ValueError("Delivery fee must be greater than zero.")
        self.__delivery_fee = new_fee
        return True

    def print_shipment(self):
        print("\n----------------------------------------")
        print("Shipment Type:", self.__class__.__name__)
        print("Tracking Code:", self.tracking_code)
        print("Description:", self.description)
        print("Weight:", self.weight, "KG")
        print("Delivery Fee:", self.delivery_fee, "EGP")
        print("Destination:", self.destination.get_full_address())
        print("Estimated Cost:", self.estimated_cost, "EGP")


# 3) StandardShipment Class
class StandardShipment(Shipment):
    # Standard shipment uses the normal Estimated Cost formula.
    pass


# 4) ExpressShipment Class
class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self.__extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        value = float(value)
        if value < 0:
            raise ValueError("Extra fee cannot be negative.")
        self.__extra_fee = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5) + self.extra_fee

    def print_shipment(self):
        super().print_shipment()
        print("Extra Fee:", self.extra_fee, "EGP")


# 5) InternationalShipment Class
class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self.__destination_country

    @destination_country.setter
    def destination_country(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Destination country cannot be empty.")
        self.__destination_country = value.strip()

    @property
    def customs_fee(self):
        return self.__customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        value = float(value)
        if value < 0:
            raise ValueError("Customs fee cannot be negative.")
        self.__customs_fee = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5) + self.customs_fee

    def print_shipment(self):
        super().print_shipment()
        print("Destination Country:", self.destination_country)
        print("Customs Fee:", self.customs_fee, "EGP")


# 6) DeliveryCenter Class
class DeliveryCenter:
    MAX_SHIPMENTS = 20

    def __init__(self, center_name):
        if not center_name.strip():
            raise ValueError("Center name cannot be empty.")

        self.center_name = center_name.strip()
        # Private list: stores up to 20 shipment objects.
        self.__shipments = [None] * self.MAX_SHIPMENTS

    # Indexer: get a shipment by its position.
    def __getitem__(self, index):
        if isinstance(index, int) and 0 <= index < self.MAX_SHIPMENTS:
            return self.__shipments[index]
        return None

    # Indexer: replace a shipment at a valid position.
    def __setitem__(self, index, shipment):
        if isinstance(index, int) and 0 <= index < self.MAX_SHIPMENTS:
            if shipment is not None and not isinstance(shipment, Shipment):
                raise TypeError("Only Shipment objects can be stored.")
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        if not isinstance(shipment, Shipment):
            raise TypeError("Only Shipment objects can be added.")

        for i in range(self.MAX_SHIPMENTS):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def search_shipment(self, code):
        for shipment in self.__shipments:
            if shipment is not None and shipment.tracking_code == code:
                return shipment
        return None

    # Remove a shipment by tracking code.
    def remove_shipment(self, code):
        for i in range(self.MAX_SHIPMENTS):
            shipment = self.__shipments[i]
            if shipment is not None and shipment.tracking_code == code:
                # Move later shipments one position to the left.
                for j in range(i, self.MAX_SHIPMENTS - 1):
                    self.__shipments[j] = self.__shipments[j + 1]
                self.__shipments[self.MAX_SHIPMENTS - 1] = None
                return True
        return False

    def print_all_shipments(self):
        print("\n==========", self.center_name, "==========")
        found = False

        for shipment in self.__shipments:
            if shipment is not None:
                shipment.print_shipment()
                found = True

        if not found:
            print("There are no shipments in this center.")


# 7) Helper Functions for User Input
def read_positive_number(message):
    while True:
        try:
            number = float(input(message))
            if number > 0:
                return number
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Please enter a valid number.")


def read_non_negative_number(message):
    while True:
        try:
            number = float(input(message))
            if number >= 0:
                return number
            print("Please enter zero or a positive number.")
        except ValueError:
            print("Please enter a valid number.")


def read_address():
    city = input("City: ").strip()
    while not city:
        print("City cannot be empty.")
        city = input("City: ").strip()

    street = input("Street: ").strip()
    while not street:
        print("Street cannot be empty.")
        street = input("Street: ").strip()

    while True:
        try:
            building = int(input("Building Number: "))
            return DeliveryAddress(city, street, building)
        except ValueError:
            print("Please enter a valid building number.")


def read_common_shipment_data():
    code = input("Tracking Code: ").strip()
    while not code:
        print("Tracking code cannot be empty.")
        code = input("Tracking Code: ").strip()

    description = input("Description: ").strip()
    while not description:
        print("Description cannot be empty.")
        description = input("Description: ").strip()

    weight = read_positive_number("Weight (KG): ")
    fee = read_positive_number("Delivery Fee (EGP): ")
    address = read_address()

    return code, description, weight, fee, address


# 8) Main Program
def main():
    print("SMART DELIVERY MANAGEMENT SYSTEM")

    center_name = input("Enter Delivery Center Name: ").strip()
    while not center_name:
        print("Center name cannot be empty.")
        center_name = input("Enter Delivery Center Name: ").strip()

    center = DeliveryCenter(center_name)

    # Create one Standard Shipment.
    print("\nEnter Standard Shipment Data")
    data = read_common_shipment_data()
    standard = StandardShipment(*data)
    center.add_shipment(standard)

    # Create one Express Shipment.
    print("\nEnter Express Shipment Data")
    data = read_common_shipment_data()
    extra_fee = read_non_negative_number("Extra Fee (EGP): ")
    express = ExpressShipment(*data, extra_fee)
    center.add_shipment(express)

    # Create one International Shipment.
    print("\nEnter International Shipment Data")
    data = read_common_shipment_data()

    country = input("Destination Country: ").strip()
    while not country:
        print("Destination country cannot be empty.")
        country = input("Destination Country: ").strip()

    customs_fee = read_non_negative_number("Customs Fee (EGP): ")
    international = InternationalShipment(*data, country, customs_fee)
    center.add_shipment(international)

    print("\nThree shipments added successfully.")

    # Print all shipments.
    center.print_all_shipments()

    # Search for a shipment.
    search_code = input("\nEnter Tracking Code to Search: ").strip()
    result = center.search_shipment(search_code)

    if result is not None:
        print("\nShipment found:")
        result.print_shipment()
    else:
        print("\nShipment not found.")

    # Remove a shipment.
    remove_code = input("\nEnter Tracking Code to Remove: ").strip()
    if center.remove_shipment(remove_code):
        print("Shipment removed successfully.")
    else:
        print("Shipment not found. Nothing was removed.")

    # Print the remaining shipments.
    print("\nRemaining Shipments:")
    center.print_all_shipments()

    # Keep the Address copy demonstration from Assignment 01.
    print("\n--- Delivery Address Copy Demonstration ---")
    address1 = DeliveryAddress("Cairo", "Tahrir Street", 15)
    address2 = copy.copy(address1)
    address2.city = "Giza"
    address2.street = "Pyramids Street"
    address2.building_number = 20

    print("Original Address:", address1.get_full_address())
    print("Copied Address:", address2.get_full_address())


if __name__ == "__main__":
    main()
