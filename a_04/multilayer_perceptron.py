import numpy as np


class MultilayerPerceptron:
    def __init__(self):
        self.network = {}

        # Input: Layer 1 weights (3x5)
        self.network["w1"] = np.array([
            [ 1, 4, -5, 4, 6],
            [ 6, 2, 6, 2, 1],
            [4, 5, 4, -3, 1]
        ])

        #bias for layer 1: Input
        self.network["b1"] = np.array([1, -1, 1, 3, -0.2])
        
        # Layer 2 weights (5x5)
        self.network["w2"] = np.array([
            [ 1, -4, 3, 5, 6],
            [ 5, 2, -5, -7, 2],
            [ 3, -1, -2, 5, 2],
            [-3, 1, 2, 6, 4],
            [ 1, 2, -4, 2, -5]
        ])

        #bias for layer 2
        self.network["b2"] = np.array([1, 3, -1, 0.2, 0])
        
        # Layer 3 weights (5x2)
        self.network["w3"] = np.array([
            [ 1, -0.5],
            [ 4, 0.2],
            [-0.2, -9],
            [ 2, 1],
            [ 5, -0.1]
        ])

        #bias for layer 3
        self.network["b3"] = np.array([0.1, -1])
        
        # Layer 4: Output weights (2x2)
        self.network["w4"] = np.array([
            [2, -0.4],
            [0.2, 4]
        ])

        #bias for layer 4: Output
        self.network["b4"] = np.array([-0.1, 0.2])

    def sigmoid(self, s):
        return 1 / (1 + np.exp(-s))

    def relu(self, s):
        return np.maximum(0, s)

    def forward(self, x):

        # Hidden Layer 1: sigmoid
        w1 = self.network["w1"]
        b1 = self.network["b1"]
        a1 = np.dot(x, w1) + b1
        z1 = self.sigmoid(a1)

        # Hidden Layer 2: sigmoid
        w2 = self.network["w2"]
        b2 = self.network["b2"]
        a2 = np.dot(z1, w2) + b2
        z2 = self.sigmoid(a2)

        # Hidden Layer 3: sigmoid
        w3 = self.network["w3"]
        b3 = self.network["b3"]
        a3 = np.dot(z2, w3) + b3
        z3 = self.sigmoid(a3)

        # Output Layer 4: ReLU
        w4 = self.network["w4"]
        b4 = self.network["b4"]
        a4 = np.dot(z3, w4) + b4
        y = self.relu(a4)

        return y


