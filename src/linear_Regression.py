w = np.zeros(n_features)
b = 0
print(w, b)

x = x.astype(int)

print(type(x), x.shape)
print(type(y), y.shape)
print(type(w), w.shape)


print(type(x_train), x_train.shape)
print(type(y_train), y_train.shape)
print(type(w), w.shape)

def cost_function(x, y, w, b):

    m = len(x)
    y_pred = np.dot(x, w) + b
    cost = np.sum((y_pred - y) ** 2) / (2 * m)
    return cost

print(cost_function(x_train,y_train,w,b))

def compute_gradient(x, y, w, b):
    m = len(x)
    y_pred = np.dot(x, w) + b
    error = y_pred - y
    dw = np.dot(x.T, error) / m
    db = np.sum(error) / m

    return dw, db

def gradient_descent(x, y, w, b, alpha, epochs):

    cost_history = []
    for i in range(epochs):
        dw, db = compute_gradient(x, y, w, b)
        w = w - alpha * dw
        b = b - alpha * db
        cost = cost_function(x, y, w, b)
        cost_history.append(cost)

        if i % 100 == 0:
            print(f"Epoch {i:4d}  Cost = {cost:.4f}")

    return w, b, cost_history

def predict(x, w, b):
    return np.dot(x, w) + b

n = x_train.shape[1]
w = np.zeros(n)
b = 0
alpha = 0.01
epochs = 1000
w, b, cost_history = gradient_descent(x_train,y_train,w,b,alpha,epochs)

