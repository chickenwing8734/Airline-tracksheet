from datetime import datetime
class Flight:
    def __init__(self, flightNo, destination, departureDate):
        self.__flightNo = flightNo
        self.__destination =destination
        self.__departureDate = departureDate
        
    @property
    def flightNo(self):
        return self.__flightNo
    
    @property
    def destination(self):
        return self.__destination
    
    @property
    def departureDate (self):
        return self.__departureDate
    
    @flightNo.setter
    def flightNo(self, newFlightNo):
        self.__flightNo = newFlightNo

    @departureDate.setter
    def departureDate (self, newDepartureDate):
        self.__departureDate = newDepartureDate

    def __str__(self):
        return f'Flight: {self.__flightNo} Destination: {self.__destination} Departure Date: {self.__departureDate:%d/%m/%Y %H:%M}'

class Passenger:
    def __init__(self, ppNo:str, name: str):
        self._ppNo = ppNo
        self._name = name
    
    @property
    def ppNo(self):
        return self._ppNo
    
    @property
    def name(self):
        return self._name
    
    def __str__(self):
        return f'Passport No: {self._ppNo} Name: {self._name}'

class Booking:
    bkNum = 1
    def __init__(self, passenger: Passenger, flight: Flight):
        self._bookingid = Booking.bkNum
        self._passenger = passenger
        self._flight = flight
        Booking.bkNum += 1

    @property
    def bookingid(self):
        return self._bookingid
    
    @property
    def passenger(self):
        return self._passenger
    
    @property
    def flight(self):
        return self._flight
    
    @bookingid.setter
    def bookingid(self,newbkNum):
        self._bookingid = newbkNum
    
    @passenger.setter
    def passenger(self,newpassenger):
        self._passenger = newpassenger

    @flight.setter
    def flight(self,newflight):
        self._flight = newflight

    def __str__(self):
        return f"Booking ID: {self._bookingid}\n Passport No: {self._passenger._ppNo} Name:{self._passenger._name} \n {self._flight}"
    
class Airline:
    def __init__(self, name:str):
        self._name = name
        self._bookings = {}
    
    @property
    def name(self):
        return self._name
    
    @property
    def bookings(self):
        return self._bookings
    
    def addBooking(self, booking:Booking):
        if booking.bookingid not in self._bookings:
            self._bookings[booking._bookingid] = booking
            return True
        
        else:
            return False
    
    def Search(self,bookingId:int):
        if bookingId in self._bookings:
            return self._bookings[bookingId]
        else:
            return None
        
    def deleteBooking(self, bookingId:int):
        if bookingId in self._bookings:
            self._bookings.pop(bookingId)
            return True
        else:
            return False
        
    def changeBooking(self,bookingId:int, flight:Flight):
        if bookingId in self._bookings:
            self._bookings[bookingId].flight = flight
            return True
        
        else:
            return False
        
    def __str__(self) -> str:
        """Returns a string of all bookings."""
        if not self._bookings:
            return "No bookings available."
        
        result = f"Airline: {self._name}\n"
        result += "Bookings:\n" + "=" * 50 + "\n"
        for booking in self._bookings.values():
            result += str(booking) + "\n" + "-" * 30 + "\n"
        return result

# Testing the complete system
if __name__ == "__main__":
    print("Testing Complete Airline System")
    print("=" * 60)
    
    # i. Create an Airline object
    airline = Airline("Singapore Airlines")
    print(f"Created airline: {airline.name}")
    print()
    
    # ii. Add several bookings
    print("Adding bookings:")
    print("-" * 30)
    
    # Create 3 Passenger objects
    p1 = Passenger("PP001", "John Lim")
    p2 = Passenger("PP002", "Sarah Tan")
    p3 = Passenger("PP003", "Mike Chen")
    
    # Create 3 Flight objects
    f1 = Flight("SQ001", "Tokyo", datetime(2024, 1, 15, 14, 30))
    f2 = Flight("SQ002", "London", datetime(2024, 1, 20, 22, 15))
    f3 = Flight("SQ003", "Sydney", datetime(2024, 1, 25, 8, 45))
    
    # Create 3 Booking objects
    booking1 = Booking(p1, f1)
    booking2 = Booking(p2, f2)
    booking3 = Booking(p3, f3)
    
    # Add bookings to airline and print booking IDs
    print(f"Adding booking ID: {booking1.bookingid} - Success: {airline.addBooking(booking1)}")
    print(f"Adding booking ID: {booking2.bookingid} - Success: {airline.addBooking(booking2)}")
    print(f"Adding booking ID: {booking3.bookingid} - Success: {airline.addBooking(booking3)}")
    print()
    
    # iii. Search for a booking based on booking id
    print("Searching for booking:")
    print("-" * 30)
    search_id = 2
    found_booking = airline.Search(search_id)
    if found_booking:
        print(f"Booking ID {search_id} found:")
        print(found_booking)
    else:
        print(f"Booking ID {search_id} not found")
    print()
    
    # iv. Change one of the bookings to another flight
    print("Changing booking flight:")
    print("-" * 30)
    new_flight = Flight("SQ004", "Paris", datetime(2024, 2, 1, 16, 20))
    change_id = 1
    if airline.changeBooking(change_id, new_flight):
        print(f"Successfully changed booking ID {change_id} to new flight")
        print(f"Updated booking details:")
        print(airline.Search(change_id))
    else:
        print(f"Failed to change booking ID {change_id}")
    print()
    
    # v. Remove one booking
    print("Removing booking:")
    print("-" * 30)
    remove_id = 3
    if airline.deleteBooking(remove_id):
        print(f"Successfully removed booking ID {remove_id}")
    else:
        print(f"Failed to remove booking ID {remove_id}")
    print()
    
    # vi. Print all the bookings
    print("All current bookings:")
    print("=" * 50)
    print(airline)

    



