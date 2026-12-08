class Vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed = max_speed
        self.mileage = mileage
model_X = Vehicle(240,18)
print("Model max speed:",model_X.max_speed)
print("Model Mileage:",model_X.mileage)
