import numpy as np

class NeuralNetwork:
    def __init__(self):
        self.weight_1 = np.random.uniform(-1,1, size=(5,4))
        self.bias_1 = np.random.uniform(-1,1,size=5)
        self.weight_2 = np.random.uniform(-1,1,size = 5)
        self.bias_2 = np.random.uniform(-1,1,size=1)

    def forward(self,inputs):
        return 2 / np.pi * np.arctan(self.weight_1 @ inputs + self.bias_1)

    def output(self,inputs):
        sum = (self.forward(inputs) @ self.weight_2) + self.bias_2
        return (2 / np.pi * np.arctan(sum) > 0)[0]

if __name__ == "__main__":
    inputs = np.array([0.5,-0.2,0.8,0.3])
    brain = NeuralNetwork()
    print(brain.output(inputs))