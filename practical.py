# Question One:
# Construct a matrix below; (10marks)

# as a NumPy array.
import numpy as np
A = np.array([[1, 0.2, 0.5],
              [0.2, 1, 0.8],
              [0.5, 0.8, 1]])
print(A)
# (i) Compute an Inversion of the matrix (Transpose)
A_T = A.T
print(A_T)
# (ii) Computer the (determinant) of the matrix if possible
det_A = np.linalg.det(A)
print(det_A)
# (iii)Decompose the matrix
eigenvalues, eigenvestors = np.linalg.eig(A)
print(eigenvalues)
print(eigenvestors)
# (iv)Transform the matrix
transformed_A = 2 * A
print(transformed_A)
# Question Two: (10 marks)
# A company observes that the daily number of customer arrivals follows a Poisson
# distribution with an average of 5 customers per day.
# (i) Generate 1,000 random samples from this Poisson distribution using Python.
Iam=5
samples = np.random.poisson(Iam,1000)
print(samples)
# (ii) Calculate and print the mean and variance of the generated samples.
mean = np.mean(samples)
variance = np.var(samples)
print("Mean:", mean)
print("variance:", variance)
# Plot a histogram of the samples to visualize the distribution
import matplotlib.pyplot as plt
plt.hist(samples, bins=15)
plt.xlabel("Number of customers")
plt.ylabel("frequency")
plt.title("poisson Distribution (mean=5)")
plt.show()
# Question Three
# Given an n-dim array with enteries: 25, 2, 5; (10 marks)
# 1. Generate a numpy array x from the given entries
x = np.array([25, 2, 5])
print(x)
# 2. What is the shape of the array x
print(x.shape)
# 3. What is its transpose
x_T = x.T
print
# 4. Compute its Norm
n_x = np.linalg.norm(x)
print(n_x)
