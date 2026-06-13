
import numpy as np
data_type = [('name', 'S15'), ('class', int), ('height', float)]
students_details = [('James', 5, 48.5), ('Nail', 6, 52.5),('Paul', 5, 42.10), ('Pit', 5, 40.11)]
# create a structured array
students = np.array(students_details, dtype=data_type)   
print("Original array:")
print(students)
print("Sort by height")
print(np.sort(students, order='height'))














import pandas as pd
import numpy as np

exam_data  = {'name': ['Anastasia', 'Dima', 'Katherine', 'James', 'Emily', 'Michael', 'Matthew', 'Laura', 'Kevin', 'Jonas'],
        'score': [12.5, 9, 16.5, np.nan, 9, 20, 14.5, np.nan, 8, 19],
        'attempts': [1, 3, 2, 3, 2, 3, 1, 1, 2, 1],
        'qualify': ['yes', 'no', 'yes', 'no', 'no', 'yes', 'yes', 'no', 'no', 'yes']}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

df = pd.DataFrame(exam_data , index=labels)
print("Summary of the basic information about this DataFrame and its data:")
print(df.info())



















import matplotlib.pyplot as plt

students_names=["sanjay","Rahul","Karan","Wasim","Ramesh","Ajay","Sartaj","Priya"]
students_marks=[35,50,20,45,25,40,25,40]

marks_perc = []
for x in students_marks:
	res = (x/50)*100
	marks_perc.append(res)

print(marks_perc)

# line chart
def marks_line_chart():
  plt.plot(students_names,students_marks)
  plt.title("Students Marks Graph")
  plt.xlabel("Students Names")
  plt.ylabel("Students Marks")
  plt.show()

marks_line_chart()

# bar chart 
def percentage_bar_chart():
  plt.bar(students_names,marks_perc)
  plt.title("Students' Percentage Graph")
  plt.xlabel("Student Names")
  plt.ylabel("Student Percentage")
  plt.show()

percentage_bar_chart()


















# Importing necessary libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading the dataset
df = pd.read_csv("USA_Housing.csv")

# Displaying the first 10 rows
print(df.head(10))

# Getting dataset information
print(df.info())

# Getting statistical summary
print(df.describe())

# Displaying column names
print(df.columns)

# Creating pairplot
sns.pairplot(df.select_dtypes(include=[np.number]))

# Creating correlation heatmap
sns.heatmap(df.select_dtypes(include=[np.number]).corr(), annot=True)

# Displaying the plots
plt.show()

























import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set style
sns.set(style="ticks")

# Load dataset
weather = pd.read_csv('Test.csv')

# Display first few rows
print(weather.head())

# Get dataset information
print(weather.info())

# Create barplot
sns.barplot(x=weather['humidity'], y=weather['temperature'])

# Create distribution plot
sns.distplot(weather['humidity'])
plt.show()

# Create distribution plot without KDE and with rug
sns.distplot(weather['humidity'], kde=False, rug=True)
plt.show()

# Create joint plot
sns.jointplot(x=weather['humidity'], y=weather['temperature'])
plt.show()

# Create hex joint plot
sns.jointplot(x=weather['humidity'], y=weather['temperature'], kind="hex")
plt.show()

# Create KDE joint plot
sns.jointplot(x=weather['humidity'], y=weather['temperature'], kind="kde")
plt.show()

# Create pairplot for selected columns
sns.pairplot(weather[['humidity', 'temperature', 'air_pollution_index']])
plt.show()

# Create stripplot
sns.stripplot(x=weather['weather_type'], y=weather['temperature'])
plt.show()

# Create stripplot with jitter
sns.stripplot(x=weather['weather_type'], y=weather['temperature'], jitter=True)
plt.show()

# Create swarmplot
sns.swarmplot(x=weather['humidity'], y=weather['temperature'])
plt.show()

# Create barplot with hue
sns.barplot(x=weather['humidity'], y=weather['temperature'], hue=weather['weather_type'])
plt.show()

# Create countplot
sns.countplot(x=weather['weather_type'])
plt.show()

# Create pointplot with hue
sns.pointplot(x=weather['humidity'], y=weather['temperature'], hue=weather['weather_type'])
plt.show()


















import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Get seaborn dataset names
print(sns.get_dataset_names())

# Load penguins dataset
df = sns.load_dataset('penguins')

# Display first 10 rows
print(df.head(10))

# Display shape
print(df.shape)

# Display last few rows
print(df.tail())

# Check for null values
print(df.isnull().sum())

# Display basic statistics
print(df.describe())

# Display data types
print(df.dtypes)

# Display dataset info
print(df.info())

# Display all statistics including categorical
print(df.describe(include='all'))

# Display correlation matrix
print(df.corr(numeric_only=True))

# Create heatmap of correlations
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()

# Create histograms
df.select_dtypes(include=[np.number]).hist(figsize=(12,8))
plt.show()

# Create box plots
df.select_dtypes(include=[np.number]).plot(kind='box', subplots=True, layout=(3,2), sharex=False, sharey=False, figsize=(8,12))
plt.show()

# Display value counts
print(df.sex.value_counts())
print(df.island.value_counts())
print(df.species.value_counts())

# Create count plots
sns.countplot(data=df, x='sex')
plt.show()

sns.countplot(data=df, x='island')
plt.show()

sns.countplot(data=df, x='species')
plt.show()

sns.countplot(data=df, x='sex', hue='species')
plt.show()

sns.countplot(data=df, x='island', hue='species')
plt.show()

sns.countplot(data=df, x='island', hue='sex')
plt.show()

# Create pairplot
sns.pairplot(data=df, hue="species")
plt.show()

























# Import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read data from CSV file
df = pd.read_csv("country_vaccinations.csv")

# Display first 10 rows
df.head(10)

# Check for any null values in each column
df.isnull().any()

# Visualize missing values using a heatmap (optimize by using a subset of data)
subset = df.iloc[:5200, :]  # Taking the first 100 rows for better performance
plt.figure(figsize=(12, 8))
sns.heatmap(subset.isnull(), cbar=False, cmap="viridis")
plt.show()

# Display first 10 rows
df.head(10)

# Drop rows where all values are NaN
df.dropna(how="all")

# Fill missing values using backward fill method
df.fillna(method="bfill")

# Interpolate missing values
df.interpolate()

# Drop all rows with any NaN values
df_dropped = df.dropna()
df_dropped












import matplotlib.pyplot as plt
x=[0,5,10,15,20,25,30]
y1=[10,15,20,20,30,15,0]
y2=[10,12,15,12,20,10,0]
plt.plot(x,y1,linestyle='dashed',marker='D')
plt.plot(x,y2,linestyle='dashed',marker='D')
plt.title('velocity-Time Graph')
plt.xlabel('Velocity m/s')
plt.ylabel('Time(s)')
plt.xlim(5,25)
plt.ylim(5,25)
plt.legend()
plt.show()
















# Import Pandas and Matplotlib
import pandas as pd
import matplotlib.pyplot as plt

# Upload File and Make a Copy of the File
countries_df = pd.read_csv('countries.csv')
countries = countries_df
countries.head(3)

# Extract the rows where the year is 1952
c_52 = countries.loc[countries['year'] == 1952]
c_52.head()

# Extract the rows where the year is 2007
c_07 = countries.loc[countries['year'] == 2007]
c_07.head()

type(c_52)

# Merge the '52 and the '07 dataframes together
c_merge = c_52.merge(c_07, left_on='country', right_on='country')
c_merge.head()

# Drop both the year columns
c_merge.drop(['year_x', 'year_y'], axis=1)
c_merge.head()

# Create a new column that takes the difference between the population_y and the population_x column
c_merge['population_growth'] = c_merge['population_y'] - c_merge['population_x']
c_merge.head()

# Test the math
31889923 - 8425333

c_merge.shape, type(c_merge)

# Sort the values so you get back the 10 countries with the biggest population growth
c_merge = c_merge.sort_values('population_growth', ascending=False).head(10)
c_merge.head(10)

# Now lets plot our data!
names = ['China', 'India', 'United States', 'Indonesia', 'Brazil', 'Pakistan', 'Bangladesh', 'Nigeria', 'Mexico', 'Philippines']
pop_grow = (c_merge['population_growth'] / 10**6)

plt.figure(figsize=(15,9))
plt.bar(names,pop_grow,width=0.6)
plt.xlabel('Country')
plt.ylabel('Population Growth (Millions)')
plt.title('Top 10 Countries w/the Biggest Population Growth from 1952 to 2007')
plt.xticks(rotation=45)

# zip joins x and y coordinates in pairs
for x,y in zip(names,pop_grow):
    label = "({:.2f}".format(y)
    
    plt.annotate(label, # this is the text
                (x,y), # this is the point to label
                textcoords="offset points", # how to position the text
                xytext=(0,10), # distance from text to points (x,y)
                ha='center') # horizontal alignment can be left, right or center

plt.show()



















import matplotlib.pyplot as plt

blood_sugar_men = [113, 85, 90, 150, 149, 88, 93, 115, 135, 80, 77, 82, 129]
blood_sugar_women = [67, 98, 89, 120, 133, 150, 84, 69, 89, 79, 120, 112, 100]

type = [blood_sugar_men, blood_sugar_women]
colors = ['g', 'r']
label = ['men', 'women']
bins = [80, 100, 125, 150]
plt.xlabel("Blood Sugar Range")
plt.ylabel("Total no. of patients")
# Diabetic blood_sugar range
#
# 80 - 100 = normal
# 100 - 125 = pre-diabetic
# above 125 = diabetic

plt.hist(type, bins=bins, width=0.95, color=colors,
    label=label, orientation="horizontal")

plt.title("Blood Sugar Level Chart")
plt.legend()
plt.show()















# Import libraries
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
%matplotlib inline

# Load dataset
HouseDF = pd.read_csv('C:/Users/Karan/Downloads/USA_Housing.csv')

# Display first few rows
HouseDF.head()

# Display dataset information
HouseDF.info()

# Display column names
HouseDF.columns

# Create pairplot
sns.pairplot(HouseDF)

# Create heatmap of correlations
sns.heatmap(HouseDF.corr(), annot=True)




















# Load Basic Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Reading the csv file
df = pd.read_csv("heart.csv")

# Display first few rows
df.head()

# Display dataset shape
df.shape

# Display column names
df.columns

# Display descriptive statistics
df.describe()

# Check for null values
df.isnull().sum()

# Display dataset information
print(df.info())

# Create histograms
df.hist(figsize=(12,12), layout=(5,3))

# Create box and whiskers plots
df.plot(kind='box', subplots=True, layout=(5,3), figsize=(12,12))
plt.show()

# Create barplot
sns.barplot(data=df, x='sex', y='chol', hue='target', palette='spring')

# Display value counts for sex column
df['sex'].value_counts()

# Display value counts for target column
df['target'].value_counts()

# Display value counts for thal column
df['thal'].value_counts()

# Create correlation heatmap
plt.figure(figsize=(20,10))
sns.heatmap(df.corr(), annot=True, cmap='terrain')

# Create countplot for sex vs target
sns.countplot(x='sex', data=df, palette='husl', hue='target')

# Create countplot for target
sns.countplot(x="target", palette="BuGn", data=df)

# Create countplot for ca vs target
sns.countplot(x="ca", hue="target", data=df)



















