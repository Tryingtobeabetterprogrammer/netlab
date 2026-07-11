# XOR_Neural_Network
# XOR Neural Network from Scratch

A simple neural network built completely from scratch using only Python.

This project implements **forward propagation**, **backpropagation**, and **gradient descent** without using any machine learning libraries like TensorFlow or PyTorch.

---

## 🚀 Features

- Built using pure Python
- Random weight initialization
- Sigmoid activation function
- Forward propagation
- Error calculation
- Backpropagation
- Gradient descent
- Trained to solve the XOR problem

---

## 🏗️ Network Architecture

```
Input Layer (2 Neurons)
      │
      ▼
Hidden Layer (2 Neurons)
      │
      ▼
Output Layer (1 Neuron)
```

Architecture:

```
2 → 2 → 1
```

---

## 📚 Dataset

| x1 | x2 | Expected Output |
|----|----|-----------------|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

---

## 🧮 Concepts Implemented

- Weight Initialization
- Bias
- Sigmoid Activation
- Forward Propagation
- Error Calculation
- Sigmoid Derivative
- Output Delta
- Hidden Layer Delta
- Gradient Descent
- Backpropagation

---

## 🛠️ Technologies Used

- Python 3
- Math Module
- Random Module

---

## ▶️ How to Run

Clone the repository:

```bash
git clone https://github.com/Tryingtobeabetterprogrammer/XOR_Neural_Network.git
```

Go to the project directory:

```bash
cd XOR_Neural_Network
```

Run:

```bash
python neural_network.py
```

---

## 📈 Example Output

```
Input: 1 0
Prediction: 0.94

Input: 1 1
Prediction: 0.03
```

The prediction is a probability between **0 and 1**.

- Close to **0** → Output is 0
- Close to **1** → Output is 1

---

## 🎯 Learning Outcome

This project was created to understand the fundamentals of neural networks, including:

- How neurons process information
- How weights and biases are updated
- How backpropagation works
- How gradient descent minimizes error

---

## 📌 Future Improvements

- Use NumPy for matrix operations
- Implement Binary Cross Entropy Loss
- Add multiple hidden layers
- Train on the MNIST handwritten digit dataset
- Build a neural network library from scratch

---

## 👨‍💻 Author

**Vijay S**

GitHub: https://github.com/Tryingtobeabetterprogrammer