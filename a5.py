from tensorflow.keras.datasets import mnist

(X_train, y_train), (X_test, y_test) = mnist.load_data()

print("Image Shape:", X_train[0].shape)
print("Digit Label:", y_train[0])