import math
import random

class NeuralNet:
    """A lightweight, zero-dependency 2-layer Neural Network (MLP) in pure Python."""
    def __init__(self, input_size, hidden_size=6, lr=0.1):
        self.lr = lr
        self.w1 = [[random.uniform(-0.5, 0.5) for _ in range(input_size)] for _ in range(hidden_size)]
        self.b1 = [0.0 for _ in range(hidden_size)]
        self.w2 = [random.uniform(-0.5, 0.5) for _ in range(hidden_size)]
        self.b2 = 0.0

    @staticmethod
    def _sigmoid(x):
        x = max(-20.0, min(20.0, x))
        return 1.0 / (1.0 + math.exp(-x))

    def predict_one(self, x):
        hidden = [
            self._sigmoid(sum(w * xi for w, xi in zip(weights, x)) + b)
            for weights, b in zip(self.w1, self.b1)
        ]
        out = self._sigmoid(sum(w * h for w, h in zip(self.w2, hidden)) + self.b2)
        return out, hidden

    def fit(self, X, y, epochs=500):
        """Train the neural network on features X and binary targets y (0 or 1)."""
        for _ in range(epochs):
            for xi, target in zip(X, y):
                out, hidden = self.predict_one(xi)
                error = target - out
                d_out = error * out * (1.0 - out)

                d_hidden = [
                    d_out * self.w2[j] * hidden[j] * (1.0 - hidden[j])
                    for j in range(len(hidden))
                ]

                for j in range(len(self.w2)):
                    self.w2[j] += self.lr * d_out * hidden[j]
                self.b2 += self.lr * d_out

                for j in range(len(self.w1)):
                    for i in range(len(xi)):
                        self.w1[j][i] += self.lr * d_hidden[j] * xi[i]
                    self.b1[j] += self.lr * d_hidden[j]
        return self

    def predict(self, X):
        """Predict probabilities for a list of feature rows."""
        return [round(self.predict_one(xi)[0], 4) for xi in X]
