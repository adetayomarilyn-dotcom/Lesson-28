class vehicle:
    print("This vehicle is a car")


    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

BMW = vehicle("BMW", 900)
Honda = vehicle("Honda", 800)
print(BMW.speed)
print(Honda.speed)