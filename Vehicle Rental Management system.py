class Vehice:
    """Base class - the root of the hierarchy."""
    def __init__ (self, brand, model, year, base_price_per_day):
        self.brand=brand
        self.model=model
        self.year=year
        self.base_price_per_day=base_price_per_day
        
    def rental_cost(self, days):
        return self.base_price_per_day*days
    
    def display_info(self):
        print(f"{self.year} {self.brand} {self.model}")
        
    def __str__ (self):
        return f"{self.brand} {self.model} ({self.year})"

if __name__ =="__main__":
    car=Vehice("Toyota", "Camry", 2025, 50)
    car.display_info()
    cost=car.rental_cost(5)
    print(f"Rental cost for 5 days:${cost}")
    print(car)
