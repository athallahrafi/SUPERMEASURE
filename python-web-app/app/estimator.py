from flask import jsonify
import numpy as np

class Estimator:
    def __init__(self, experimental_data):
        self.experimental_data = experimental_data

    def estimate_performance(self, input_variables):
        # Example estimation logic using linear regression
        if not self.experimental_data:
            return {"error": "No experimental data available for estimation."}

        X = np.array([data['input'] for data in self.experimental_data])
        y = np.array([data['output'] for data in self.experimental_data])

        # Fit a linear model
        coefficients = np.polyfit(X, y, 1)
        estimated_output = np.polyval(coefficients, input_variables)

        return {"estimated_output": estimated_output.tolist(), "coefficients": coefficients.tolist()}

    def add_experimental_data(self, input_value, output_value):
        self.experimental_data.append({'input': input_value, 'output': output_value})

    def clear_data(self):
        self.experimental_data = []