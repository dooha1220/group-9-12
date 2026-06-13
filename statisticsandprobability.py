# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from google.colab import files
uploaded = files.upload()

# Import dataset
data = pd.read_csv('Titanic Dataset.csv')
data.head(5)

# Check the datatype
data.dtypes

# Check Null Values
data.isnull().sum()










####**Import Libraries**

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

"""####**Import Dataset**"""

from google.colab import files
uploaded = files.upload()

# Import dataset
data = pd.read_csv('Weather Dataset.csv')

data.head(5)

data.info()

"""####**Check Null Values**"""

data.isnull().sum()

"""**No feature has any null values**

#### **Mean, Variance and Standard Deviation of Temperature (C)**
"""

mean_temp = np.mean(data['Temperature (C)'])
print("Mean Temperature is :", mean_temp)

var_temp = np.var(data['Temperature (C)'])
print("Variation of Temperature is :", var_temp)

standard_deviation_temp = np.std(data['Temperature (C)'])
print("Standard Deviation of Temperature is :", standard_deviation_temp)

"""#### **Mean, Variance and Standard Deviation of Temperature (C) for every month**"""

for i in range(1, 13):
  month = data.loc[data["month"] == i]["Temperature (C)"]
  print("For month "+str(i))
  print("Mean temperature is "+ str(np.mean(month)))
  print("Standard deviation is "+ str(np.std(month))+"\n")





























  ####**Import Libraries**

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

"""####**Import Dataset**"""

from google.colab import files
uploaded = files.upload()

# Import dataset
data = pd.read_csv('Titanic Dataset.csv')

data.head(5)

"""####**Check Null Values**"""

data.isnull().sum()

"""**Null values present in Cabin -**

#### **Quartiles of Feature Age**
"""

age_q1 = np.quantile(data['Age'], 0.25)
age_q2 = np.quantile(data['Age'], 0.50)
age_q3 = np.quantile(data['Age'], 0.75)

print("Age Quartiles -")
print("Q1 -", age_q1)
print("Q2 -", age_q2)
print("Q3 -", age_q3)

"""#### **Interquartile Range of Feature Age**"""

IQR_age = age_q3 - age_q1
print("Interquartile Range :", IQR_age)

"""#### **Plot Histogram for feature Age**"""

plt.hist(data['Age'])
plt.ylabel("Count of Passengers")
plt.xlabel("Age")

"""#### **Quartiles for feature Fare**"""

fare_q1 = np.quantile(data['Fare'], 0.25)
fare_q2 = np.quantile(data['Fare'], 0.50)
fare_q3 = np.quantile(data['Fare'], 0.75)

print("Fare Quartiles -")
print("Q1 -", fare_q1)
print("Q2 -", fare_q2)
print("Q3 -", fare_q3)

"""#### **Interquartile Range of Feature Fare**"""

IQR_fare = fare_q3 - fare_q1
print("Interquartile Range :", IQR_fare)

"""#### **Plot histogram for feature Fare**"""

bins =np.arange(0,250,20)
plt.hist(data['Fare'], bins=np.arange(1,250, 20))
plt.ylabel("Count of Passengers")
plt.xlabel("Fare")
plt.xticks(bins)



















####**Import Libraries**

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

"""####**Import Dataset**"""

from google.colab import files
uploaded = files.upload()

# Import dataset
data = pd.read_csv('Titanic Dataset.csv')

data.head(5)

"""####**Check Null Values**"""

data.dtypes

"""#### **Nominal and Ordinal Categorical Features -**


"""

# Nominal Categorical Variables
nominal_cat = ['Name','Ticket','Cabin']

# Ordinal Categorical Variables
ordinal_cat = ['Embarked','Gender']

"""#### **Median value of feature Gender and Embarked**"""

data['Gender'].value_counts()

gender_categories = ['Female','Male']

data['Gender'] = pd.Categorical(data['Gender'], gender_categories, ordered=True)

median_index = np.median(data['Gender'].cat.codes)
median_gender = gender_categories[int(median_index)]
print(median_gender)

data['Embarked'].value_counts()

embarked_categories = ['S','C','Q']

data['Embarked'] = pd.Categorical(data['Embarked'], embarked_categories, ordered=True)

median_index = np.median(data['Embarked'].cat.codes)
median_embarked = embarked_categories[int(median_index)]
print(median_embarked)

























####**Import Libraries**

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

"""####**Import Dataset**"""

from google.colab import files
uploaded = files.upload()

# Import dataset
data = pd.read_csv('Titanic Dataset.csv')

data.head(5)

"""#### **Minimum and Maximum Values of Age**"""

minimum_age = data['Age'].min()
print('Minimum Age :', minimum_age)

maximum_age = data['Age'].max()
print('Maximum Age :', maximum_age)

"""#### **Creating binned age and giving it a label**"""

bins = [0, 15, 30, 45, 60, 75]

data['binned_age'] = pd.cut(data['Age'], bins)

print(data[['binned_age', 'Age']].head())

age_labels = ['Young', 'Young - Adult', 'Middle Aged', 'Middle-Older Age', 'Senior']
 
# Bin the values of the 'Age' column and specify the labels 
data['binned_age'] = pd.cut(data['Age'], bins, labels = age_labels)

"""#### **Barplot for binned age**"""

data['binned_age'].value_counts().plot(kind='bar')
 
# Label the bar graph
plt.title('Dance Class Age Distribution')
plt.xlabel('Ages')
plt.ylabel('Count')

"""**Conclusion**
 
- Features Gender and Embarked have only 2 and 3 categories respectively
- Other categorcial features have too many categories to even collapse

#### **Check distribution and skewness of all the features**
"""

labels = ['PassengerId','Survived','Pclass','Age','SibSp','Parch','Fare']
for label in labels:
  print('Distribution of', label)
  sns.distplot(data[label])
  plt.show()
  print('Skewness -', data[label].skew())

"""**Conclusion**

- Features - SibSp, Parch and Fare are skewed

#### **Log Transform Skewed Features**
"""

data['log_SibSp'] = np.log(data['SibSp'])
data['log_Parch'] = np.log(data['Parch'])
data['log_Fare'] = np.log(data['Fare'])


























####**Import Libraries**

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

"""####**Import Dataset**"""

from google.colab import files
uploaded = files.upload()

# Import dataset
data = pd.read_csv('Titanic Dataset.csv')

data.head(5)

"""#### **Passengers belonging from which gender survived the most**"""

sns.countplot(data['Gender'], hue=data['Survived'])

"""#### **Passengers belonging from which PClass survived the most and the least**"""

sns.countplot(data['Pclass'], hue=data['Survived'])

"""#### **Highest number of passengers belong to which Age**"""

sns.distplot(data['Age'],kde=False,bins=40)

"""#### **Highest number of passengers belong to which Gender**"""

sns.countplot(data['Gender'])

"""#### **Is SibSp correlated/associated with Survived feature**"""

sns.countplot(x='Survived', hue='SibSp', data=data, palette="mako")

"""#### **Is Parch correlated/associated with Survived feature**"""

sns.countplot(x='Survived', hue='Parch', data=data, palette="mako")

"""#### **Is the feature Fare having normal distribution/spread of data**"""

sns.distplot(data['Fare'])
plt.show()

"""#### **Check the age group of majority of people belonging to PClass=1**"""

sns.boxplot(x='Pclass',y='Age',data=data,palette='winter')

"""#### **Check the correlation of all the features with target variable ‘Survived’**"""

sns.heatmap(data.corr())




















import random

def pick_ball_experiment():
	# defining our balls as lists
	balls = ['Blue', 'Red', 'Green']

	# "flipping" coins randomly
	result = random.choice(balls)

	#Finding the probability 
	pro = balls.count('Red')/len(balls)
	print("Probability of Picking Red Ball is:", pro)

	# checking if red ball was picked
	if result == 'Red':
		return 'Red Ball was Picked'
	else:
		return 'Better Luck Next Time'
		
res = pick_ball_experiment()
print(res)	


















# Create the two sets of two guest lists
set1 = {'A', 'B', 'C', 'D', 'E'}
set2 = {'B', 'D', 'V', 'X', 'Y', 'Z'}

# Find union of two sets
union = set1.union(set2)

# Converting set into list 
# to find total guests to be invited in party
total_guests = list(union)

print("Total guests to be invited in party are :", len(total_guests))
print("Guest List :", total_guests)






















def a_and_b(a, b):

	if a==1:
		prob_student = 0.3
		if b ==1:
			prob_dining = 0.75
		else:
			prob_dining = 0.25
		print("Probability of a given b:", prob_dining)

	if a==2:
		prob_student=0.7
		if b==1:
			prob_dining = 0.6
		else:
			prob_dining = 0.4
		print("Probability of a given b:", prob_dining)
	
	prob_a_and_b = prob_student*prob_dining
	return round(prob_a_and_b, 3)

print("Check the probability of any event occuring. First enter your choices.")

print("Is the student a Freshman? \n 1. Yes \n 2. No")
a = int(input("Enter your choice (1/2): "))

print("Is student eating in dining hall? \n 1. Yes \n 2. No")
b = int(input("Enter your choice (1/2): "))

print("Here is the probability of both the events occuring :", a_and_b(a, b))






















def find_prob(a,b):

	if a==1:
		prob_a = 0.2
		if b==1:
			prob_bga = 0.85
		elif b==2:
			prob_bga = 0.15
		else:
			print("Invalid Choice")
		prob_a_and_b = prob_a * prob_bga
		print("Proability of b given a:", prob_bga)
		print("Probability of both the events occuring:", prob_a_and_b)

	elif a==2:
		prob_a = 0.8
		if b==1:
			prob_bga = 0.02
		elif b==2:
			prob_bga = 0.98
		else:
			print("Invalid Choice")
		prob_a_and_b = prob_a * prob_bga
		print("Proability of b given a:", prob_bga)
		print("Probability of both the events occuring:", prob_a_and_b)

	else:
		print("Invalid Choice")

print("Let's calculate probability. Please enter choices for the events...")

print("Person has step throat? \n 1. Yes \n 2. No")
a = int(input("Enter your choice (1/2): "))

print("Person has tested positive? \n 1. Yes \n 2. No")
b = int(input("Enter your choice (1/2): "))

print("Probabilities for event a and b:")
find_prob(a,b)


























import scipy.stats as stats

# expected value = 10, probability of observing 6
prob1 = stats.poisson.pmf(6, 10)
print("probability of raining for exactly 6 days :", prob1)

# expected value = 10, probability of observing 12-14
prob2 = stats.poisson.pmf(12, 10) + stats.poisson.pmf(13, 10) + stats.poisson.pmf(14, 10)
print("probability of raining for 12-14 days :", prob2)
















import numpy as np

#Below is an array that represents the puppies we have in our sample, where 1 
#represents the puppies with blue eyes, and 0 represents the puppies with hazel eyes.

np.random.seed(42)

puppies = np.array([1,0,1,1,1,1,0,0,0,0,1,1,1,1,1,1,1,1,1,1])

#Finding the proportion of puppies with blue eyes in the above array. 
#Storing this value in a variable p

p=puppies.mean()
print("Mean", p)
print("Standard Deviation", puppies.std())
print("Variance", puppies.var())

#Using numpy's random.choice to simulate 5 draws from the puppies array.
np.random.choice(puppies, size=(1,5), replace=True)
np.random.choice(puppies, size=(1,5), replace=True).mean()

#Proportion of sample with blue eyes in 0.8

#Repeating the above to obtain 10,000 additional proportions, where 
#each sample was of size 5. Storing these in a variable called sample_props
print("\nSampling Distribution with size 5 \n")
sample_props= []
for i in range(10000):
    sample = np.random.choice(puppies, 5, replace=True)
    sample_props.append(sample.mean())
sample_props = np.array(sample_props)

#The mean of the sampling distribution
sm = sample_props.mean()
print("Mean", sample_props.mean())
print("Standard Deviation", sample_props.std())
print("Variance", sample_props.var())

print("\nSampling Distribution with size 20 \n")

#Let's repeat all these steps with a new sample, this time size 20.
twenty_sample_props= []
for i in range(10000):
    sample = np.random.choice(puppies, 20, replace=True)
    twenty_sample_props.append(sample.mean())
twenty_sample_props = np.array(twenty_sample_props)

print("New Mean", twenty_sample_props.mean())
print("New Standard Deviation", twenty_sample_props.std())
print("New Variance", twenty_sample_props.var())



























