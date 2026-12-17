class MLModel:
    def __init__(self, model_name, learning_rate):
        self.model_name = model_name
        self.learning_rate = learning_rate

    def train(self):
        print(f"{self.model_name}: training "
              f"(learning rate = {self.learning_rate})")

    def predict(self, data):
        print(f"{self.model_name}: making predictions for {data}")


class LinearRegression(MLModel):
    def train(self):
        print(f"{self.model_name}: fitting a best-fit line "
              f"(learning rate = {self.learning_rate})")

    def predict(self, data):
        print(f"{self.model_name}: predicting numeric values for {data}")


class DecisionTree(MLModel):
    def train(self):
        # Standard decision trees don't use a learning rate
        print(f"{self.model_name}: splitting the data into branches")

    def predict(self, data):
        print(f"{self.model_name}: following the branches to classify {data}")


class NeuralNetwork(MLModel):
    def __init__(self, model_name, learning_rate, epochs):
        super().__init__(model_name, learning_rate)
        self.epochs = epochs

    def train(self):
        print(f"{self.model_name}: training for {self.epochs} epochs "
              f"(learning rate = {self.learning_rate})")


# Each model is paired with some example data
experiments = [
    (LinearRegression("Linear Regression", 0.01), [50, 75, 100]),
    (DecisionTree("Decision Tree", 0.1), ["sample A", "sample B"]),
    (NeuralNetwork("Neural Network", 0.001, 20), ["image 1", "image 2"]),
]

for model, data in experiments:
    model.train()
    model.predict(data)
    print("-" * 50)