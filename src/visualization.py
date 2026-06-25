import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))
plt.plot(cost_history,color="blue",linewidth=3)
plt.xlabel("Epoch")
plt.ylabel("Cost")
plt.title("Gradient Descent Convergence")
plt.grid(True)
plt.show()


residual=y_test-y_pred

plt.figure(figsize=(8,5))
plt.scatter(y_pred,residual)
plt.axhline(y=0,color='red')
plt.xlabel("Predicted")
plt.ylabel("Residual")
plt.title("Residual Plot")
plt.grid(True)
plt.show()