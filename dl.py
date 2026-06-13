import pandas as pd
import numpy as np
from keras.models import Sequential
from keras.layers import Dense

from google.colab import files
file = files.upload()

# load dataset
df = pd.read_csv("housing_data.csv")
df.head()

# split into input (X) and output (Y) variables
y = df.pop('AboveMedianPrice')
x = df

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=0)

# create model
model = Sequential()
model.add(Dense(10, input_dim=10, kernel_initializer='normal', activation='relu'))
model.add(Dense(6, kernel_initializer='normal', activation='relu'))
model.add(Dense(1, kernel_initializer='normal'))
# Compile model
model.compile(loss='mean_squared_error', optimizer='adam')

# Fitting the ANN to the Training set
model_history=model.fit(X_train, y_train, batch_size = 10, epochs = 100)

# list all data in history
model.summary()
#total params are total number of weights and biases

# Predict the Test set results
Y_pred = model.predict(X_test)
Y_pred



# Calculate the Model Performance
from sklearn.metrics import mean_absolute_error
mae = mean_absolute_error(y_test, Y_pred)

mae

"""### Model Accuracy = 1-0.30 = 0.70"""













"""### **1. Import Necessary Libraries**"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

"""### **2. Import Dataset**"""

from google.colab import files
uploaded = files.upload()

df = pd.read_csv('Churn_Modelling.csv')
df.head()

df.info()

df.describe()

"""**Conclusion -**
1. Dataset Shape - (10000, 14)
2. Numerical features - 11
3. Categorical features - 3
4. Null Values - 0

### **3. Data Preprocessing**

#### **3.1. Label Encoding**
"""

from sklearn.preprocessing import LabelEncoder
lb = LabelEncoder()

df['Geography'] = lb.fit_transform(df['Geography'])
df['Gender'] = lb.fit_transform(df['Gender'])

df

df.info()

"""#### **3.2. Feature Selection**"""

df = df.drop(['RowNumber', 'CustomerId', 'Surname'], axis=1)

df.shape

"""#### **3.3. Train Test Split**"""

y = df.pop('Exited')
X = df

X.shape

y.shape

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

"""#### **3.4. Feature Scaling**"""

from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.fit_transform(X_test)

X_train
























"""### **1. Import Necessary Libraries**"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

"""### **2. Import Dataset**"""

from google.colab import files
uploaded = files.upload()

df = pd.read_csv('Churn_Modelling.csv')
df.head()

df.info()

df.describe()

"""**Conclusion -**
1. Dataset Shape - (10000, 14)
2. Numerical features - 11
3. Categorical features - 3
4. Null Values - 0

### **3. Data Preprocessing**

#### **3.1. Label Encoding**
"""

from sklearn.preprocessing import LabelEncoder
lb = LabelEncoder()

df['Geography'] = lb.fit_transform(df['Geography'])
df['Gender'] = lb.fit_transform(df['Gender'])

df

df.info()

"""#### **3.2. Feature Selection**"""

df = df.drop(['RowNumber', 'CustomerId', 'Surname'], axis=1)

df.shape

"""#### **3.3. Train Test Split**"""

y = df.pop('Exited')
X = df

X.shape

y.shape

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

"""#### **3.4. Feature Scaling**"""

from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.fit_transform(X_test)

X_train

"""### **4. Model Building**"""

import keras
from keras.models import Sequential
from keras.layers import Dense
from keras.layers import LeakyReLU, PReLU, ELU
from keras.layers import Dropout

#initialize the ANN
classifier = Sequential()

# Add the input layer and the first hidden layer
classifier.add(Dense(units = 6, kernel_initializer = 'he_uniform',activation='relu',input_dim = 10))

# Add the second hidden layer
classifier.add(Dense(units = 6, kernel_initializer = 'he_uniform',activation='relu'))

# Add the output layer
classifier.add(Dense(units = 1, kernel_initializer = 'glorot_uniform', activation = 'sigmoid'))

# Compile the ANN
classifier.compile(optimizer = 'Adamax', loss = 'binary_crossentropy', metrics = ['accuracy'])

# Fitting the ANN to the Training set
model_history=classifier.fit(X_train, y_train, batch_size = 10, epochs = 100)

# list all data in history
classifier.summary()
#total params are total number of weights and biases

"""### **5. Model Evaluation**"""

# Predict the Test set results
Y_pred = classifier.predict(X_test)
Y_pred

Y_pred = (Y_pred > 0.5)

Y_pred

# Confusion Matrix
from sklearn.metrics import confusion_matrix
cm = confusion_matrix(y_test, Y_pred)
print(cm)

# Calculate the Accuracy
from sklearn.metrics import accuracy_score
score=accuracy_score(Y_pred,y_test)

print(score)






















### **1. Import Libraries**
"""

# Import Libraries
import keras
import tensorflow.keras
from keras.datasets import mnist
from keras.models import Sequential
from keras.layers import Dense, Flatten, Dropout
from keras.layers import Conv2D, MaxPooling2D
import matplotlib.pyplot as plt
from keras.constraints import maxnorm
from keras.utils import np_utils 
from tensorflow.keras.optimizers import SGD

"""### **2. Import Dataset**"""

# Load Dataset and split it into train and test 
from keras.datasets import cifar10
(x_train, y_train), (x_test, y_test) = cifar10.load_data()

# Let's check few images of this dataset
# plot first few images
for i in range(9):
	# define subplot
	plt.subplot(330 + 1 + i)
	# plot raw pixel data
	plt.imshow(x_train[i], cmap=plt.get_cmap('gray'))
# show the figure
plt.show()

"""### **3. Preprocess this dataset**

- The image data cannot be fed directly into the model so we need to perform some operations and process the data to make it ready for our neural network.
"""

# convert class vectors to binary class matrices
from tensorflow.keras.utils import to_categorical
num_classes = 10
y_train = to_categorical(y_train, num_classes)
y_test = to_categorical(y_test, num_classes)

# convert from integers to floats
x_train = x_train.astype('float32')
x_test = x_test.astype('float32')

# normalize to range 0-1
x_train /= 255
x_test /= 255

# Let's check normalized images
print('x_train shape:', x_train.shape)
print(x_train.shape[0], 'train samples')
print(x_test.shape[0], 'test samples')

"""### **4. Model Building**"""

# Building Models
# Adding layers one by one
# Since this is a classification problem -
# activation function for hidden layer - relu
# activation function for output layer - softmax
# Input shape (since coloured and 32x32 pixels) - (32,32,3)
# Output shape - 10 
# Drop out layer is added to deactivate some of the neurons for that layer
model = Sequential()
model.add(Conv2D(32, (3, 3), input_shape=(32,32,3), activation='relu', padding='same')) 
model.add(Dropout(0.2)) 
model.add(Conv2D(32, (3, 3), activation='relu', padding='same')) 
model.add(MaxPooling2D(pool_size=(2, 2))) 
model.add(Conv2D(64, (3, 3), activation='relu', padding='same')) 
model.add(Dropout(0.2)) 
model.add(Conv2D(64, (3, 3), activation='relu', padding='same')) 
model.add(MaxPooling2D(pool_size=(2, 2))) 
model.add(Conv2D(128, (3, 3), activation='relu', padding='same')) 
model.add(Dropout(0.2)) 
model.add(Conv2D(128, (3, 3), activation='relu', padding='same')) 
model.add(MaxPooling2D(pool_size=(2, 2))) 
model.add(Flatten()) 
model.add(Dropout(0.2)) 
model.add(Dense(1024, activation='relu', kernel_constraint=maxnorm(3))) 
model.add(Dropout(0.2)) 
model.add(Dense(512, activation='relu', kernel_constraint=maxnorm(3))) 
model.add(Dropout(0.2)) 
model.add(Dense(num_classes, activation='softmax'))
print(model.summary())

# Model Compilation
# This is a multi class classification problem
# thus loss function - categorical cross entropy and metrics as accuracy
# Optimizer being used is SGD (Stochastic Gradient Descent)
# lr stands for learning rate
opt = SGD(learning_rate=0.01, momentum=0.9, decay=0.0002, nesterov=False)
model.compile(loss='categorical_crossentropy', optimizer=opt, metrics=['accuracy'])











# 1. Install required library
!pip install np_utils

# 2. Import required libraries
from google.colab import files
import numpy as np
from keras.preprocessing.image import load_img
from keras.preprocessing.image import img_to_array
from numpy import argmax
from keras.models import load_model

# 3. Upload image
print("Step 1: Please upload an image.")

file = files.upload()

filename = list(file.keys())[0]

print("Image uploaded successfully!")
print("Uploaded image file:", filename)

# 4. Create image preparation function
print("Step 2: Image preparation function is ready.")

def load_image(filename):
    print("Loading image...")

    # 5. Load the image and resize it to 32x32
    img = load_img(filename, target_size=(32, 32))

    print("Image loaded successfully.")
    print("Resizing image to 32x32 pixels...")

    # 6. Convert image to array
    img = img_to_array(img)
    print("Image converted into number format.")

    # 7. Reshape image for the model
    img = img.reshape(1, 32, 32, 3)
    print("Image reshaped for the model.")

    # 8. Normalize image, same as training data
    img = img.astype('float32')
    img = img / 255.0
    print("Image normalized successfully.")

    return img

# 9. Prepare prediction code
print("Step 3: Prediction code is ready.")

def run_example():
    print("Preparing the uploaded image for prediction...")

    # 10. Load the uploaded image automatically
    img = load_image(filename)

    print("Loading trained model...")

    # 11. Load model
    model = load_model('classifier.h5')

    print("Model loaded successfully.")
    print("Predicting the image class...")

    # 12. Predict the class
    result = model.predict(img)

    print("Prediction completed successfully!")
    print("Prediction probabilities:")
    print(result)

    # 13. Get class with highest probability
    predicted_class = argmax(result)

    print("Final predicted class:")

    # 14. Print the predicted class name
    if predicted_class == 0:
        print('Airplane')
    elif predicted_class == 1:
        print('Automobile')
    elif predicted_class == 2:
        print('Bird')
    elif predicted_class == 3:
        print('Cat')
    elif predicted_class == 4:
        print('Deer')
    elif predicted_class == 5:
        print('Dog')
    elif predicted_class == 6:
        print('Frog')
    elif predicted_class == 7:
        print('Horse')
    elif predicted_class == 8:
        print('Ship')
    elif predicted_class == 9:
        print('Truck')

# 15. Entry point, run the example
run_example()
































### **1. Import Libraries**
"""

# Import Libraries
import keras
import tensorflow.keras
from keras.datasets import mnist
from keras.models import Sequential
from keras.layers import Dense, Flatten
from keras.layers import Conv2D, MaxPooling2D
import matplotlib.pyplot as plt
from tensorflow.keras.optimizers import SGD

"""### **2. Import Dataset**"""

# Load Dataset and split it into train and test 
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# Let's check shape of different datasets
print("Train Dataset (x) :", x_train.shape)
print("Train Dataset (y) :", y_train.shape)
print("Test Dataset (x) :", x_test.shape)
print("Test Dataset (y) :", y_test.shape)

"""### Let's Understand these dimensions here -

- It is a dataset of 60,000 small squares 
- 28×28 pixel grayscale images of handwritten single digits between 0 and 9.
"""

# Let's check few images of this dataset
# plot first few images
for i in range(9):
	# define subplot
	plt.subplot(330 + 1 + i)
	# plot raw pixel data
	plt.imshow(x_train[i], cmap=plt.get_cmap('gray'))
# show the figure
plt.show()

"""### **3. Preprocess this dataset**

- The image data cannot be fed directly into the model so we need to perform some operations and process the data to make it ready for our neural network.
- The dimension of the training data is (60000,28,28). The CNN model will require one more dimension so we reshape the matrix to shape (60000,28,28,1).
"""

# Let's reshape the training and testing data
x_train = x_train.reshape(x_train.shape[0], 28, 28, 1)
x_test = x_test.reshape(x_test.shape[0], 28, 28, 1)
input_shape = (28, 28, 1)

# convert class vectors to binary class matrices
from tensorflow.keras.utils import to_categorical
num_classes = 10
y_train = to_categorical(y_train, num_classes)
y_test = to_categorical(y_test, num_classes)

# convert from integers to floats
x_train = x_train.astype('float32')
x_test = x_test.astype('float32')

# normalize to range 0-1
x_train /= 255
x_test /= 255

# Let's check normalized images
print('x_train shape:', x_train.shape)
print(x_train.shape[0], 'train samples')
print(x_test.shape[0], 'test samples')

"""### **4. Model Building**"""

# Set values for major parameters for model training
batch_size = 128
num_classes = 10
epochs = 10

# Building Models
# Adding layers one by one
# Since this is a classification problem -
# activation function for hidden layer - relu
# activation function for output layer - softmax
# Input shape (since grayscale) - (28,28,1)
# Output shape - 10
model = Sequential()
model.add(Conv2D(32, kernel_size=(3, 3),activation='relu',input_shape=input_shape))
model.add(MaxPooling2D(pool_size=(2, 2)))
model.add(Flatten())
model.add(Dense(256, activation='relu'))
model.add(Dense(num_classes, activation='softmax'))

# Model Compilation
# This is a multi class classification problem
# thus loss function - categorical cross entropy and metrics as accuracy
# Optimizer being used is SGD (Stochastic Gradient Descent)
# lr stands for learning rate
opt = SGD(lr=0.01)
model.compile(loss='categorical_crossentropy', optimizer=opt, metrics=['accuracy'])





























### **1. Import Libraries**
"""

# Import Libraries
import keras
import tensorflow.keras
from keras.datasets import mnist
from keras.models import Sequential
from keras.layers import Dense, Flatten
from keras.layers import Conv2D, MaxPooling2D
import matplotlib.pyplot as plt
from tensorflow.keras.optimizers import SGD

"""### **2. Import Dataset**"""

# Load Dataset and split it into train and test 
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# Let's check shape of different datasets
print("Train Dataset (x) :", x_train.shape)
print("Train Dataset (y) :", y_train.shape)
print("Test Dataset (x) :", x_test.shape)
print("Test Dataset (y) :", y_test.shape)

"""### Let's Understand these dimensions here -

- It is a dataset of 60,000 small squares 
- 28×28 pixel grayscale images of handwritten single digits between 0 and 9.
"""

# Let's check few images of this dataset
# plot first few images
for i in range(9):
	# define subplot
	plt.subplot(330 + 1 + i)
	# plot raw pixel data
	plt.imshow(x_train[i], cmap=plt.get_cmap('gray'))
# show the figure
plt.show()

"""### **3. Preprocess this dataset**

- The image data cannot be fed directly into the model so we need to perform some operations and process the data to make it ready for our neural network.
- The dimension of the training data is (60000,28,28). The CNN model will require one more dimension so we reshape the matrix to shape (60000,28,28,1).
"""

# Let's reshape the training and testing data
x_train = x_train.reshape(x_train.shape[0], 28, 28, 1)
x_test = x_test.reshape(x_test.shape[0], 28, 28, 1)
input_shape = (28, 28, 1)

# convert class vectors to binary class matrices
from tensorflow.keras.utils import to_categorical
num_classes = 10
y_train = to_categorical(y_train, num_classes)
y_test = to_categorical(y_test, num_classes)

# convert from integers to floats
x_train = x_train.astype('float32')
x_test = x_test.astype('float32')

# normalize to range 0-1
x_train /= 255
x_test /= 255

# Let's check normalized images
print('x_train shape:', x_train.shape)
print(x_train.shape[0], 'train samples')
print(x_test.shape[0], 'test samples')

"""### **4. Model Building**"""

# Set values for major parameters for model training
batch_size = 128
num_classes = 10
epochs = 10

# Building Models
# Adding layers one by one
# Since this is a classification problem -
# activation function for hidden layer - relu
# activation function for output layer - softmax
# Input shape (since grayscale) - (28,28,1)
# Output shape - 10
model = Sequential()
model.add(Conv2D(32, kernel_size=(3, 3),activation='relu',input_shape=input_shape))
model.add(MaxPooling2D(pool_size=(2, 2)))
model.add(Flatten())
model.add(Dense(256, activation='relu'))
model.add(Dense(num_classes, activation='softmax'))

# Model Compilation
# This is a multi class classification problem
# thus loss function - categorical cross entropy and metrics as accuracy
# Optimizer being used is SGD (Stochastic Gradient Descent)
# lr stands for learning rate
opt = SGD(lr=0.01)
model.compile(loss='categorical_crossentropy', optimizer=opt, metrics=['accuracy'])

"""### **5. Model Training**"""

# Fit dataset into model
# Save the model as well after training
hist = model.fit(x_train, y_train,batch_size=batch_size,epochs=epochs,verbose=1,validation_data=(x_test, y_test))
print("The model has successfully trained")
model.save('mnist.h5')
print("Saving the model as mnist.h5")

"""### **6. Model Evaluation**"""

score = model.evaluate(x_test, y_test, verbose=0)
print('Test loss:', score[0])
print('Test accuracy:', score[1])

"""### **7. Digit Recognition using this model**"""

# make a prediction for a new image.
from numpy import argmax
from keras.preprocessing.image import load_img
from keras.preprocessing.image import img_to_array
from keras.models import load_model
from google.colab import files

file = files.upload()

# load and prepare the image
def load_image(filename):
	# load the image
	img = load_img(filename, grayscale=True, target_size=(28, 28))
	# convert to array
	img = img_to_array(img)
	# reshape into a single sample with 1 channel
	img = img.reshape(1, 28, 28, 1)
	# prepare pixel data
	img = img.astype('float32')
	img = img / 255.0
	return img

# load an image and predict the class
def run_example():
	# load the image
	img = load_image('sample_image.png')
	# load model
	model = load_model('mnist.h5')
	# predict the class
	predict_value = model.predict(img)
	digit = argmax(predict_value)
	print(digit)

# entry point, run the example
run_example()




































