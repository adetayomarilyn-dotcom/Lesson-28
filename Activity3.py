class parrot:
    print("This parrot is a bird")
    size  = "small"
    def __init__(self, noise, color):
        self.noise = noise
        self.color = color
p = parrot("squawk", "green")
print(p.noise)
g = parrot("squeal", "blue")
print(g.color)
print(g.size)
print(p.size)