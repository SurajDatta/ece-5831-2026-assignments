import numpy as np
from multilayer_perceptron import MultilayerPerceptron

if __name__ == "__main__":

    mlp = MultilayerPerceptron()

    x1, x2, x3 = 1, -0.5, 4

    x = np.array([x1, x2, x3])
    y = mlp.forward(x)

    print("output of mlp: ", y)
