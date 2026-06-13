print("What is the type of above given database - \n 1)Relational Database \n 2)Non-Relational Database")
answer = int(input("Enter your guess here..."))
if answer == 2:
    print("You guessed it right!")
else:
    print("Unfortunately your guess was wrong.")

print("\nPlease tell your mentor why you guessed this?")







#### **1. Import Database**
"""

# Import file from your system
from google.colab import files
file = files.upload()

"""#### **2. Connect with SQLite Database**"""

# Connect with sqlite database
# Import necessary libraries
import sqlite3

database = 'database.sqlite'

conn = sqlite3.connect(database)
print('Opened data successfully')

# Read SQL query for getting all the tables of database into a dataframe
import pandas as pd
tables = pd.read_sql("""SELECT * 
                    FROM sqlite_master
                    WHERE type='table';""", conn)
tables

# Read Table from the database into dataframe
matches = pd.read_sql("""SELECT *
                        FROM Match;""", conn)

# Print Table info
matches.info()
















# 1. Import dataset
from google.colab import files
file = files.upload()


"""#### **2. Connect with SQLite Database**"""

# Connect with sqlite database
# Import necessary libraries
import sqlite3

database = 'database.sqlite'

conn = sqlite3.connect(database)
print('Opened data successfully')

# Read SQL query for getting all the tables of database into a dataframe
import pandas as pd
tables = pd.read_sql("""SELECT * 
                    FROM sqlite_master
                    WHERE type='table';""", conn)
tables

# Check team id of all teams
teams = pd.read_sql("""SELECT *
                        FROM Team;""", conn)
teams

# Read Table from the database into dataframe
matches = pd.read_sql("""SELECT *
                        FROM Match;""", conn)

"""**Conclusion -**

- 12 Numeric features (Integer and Numeric) and 1 categorical feature (Text)
- 3 columns with null values
"""

matches

# Check details of all the matches won by Mumbai Indians
MI_wins = pd.read_sql("""SELECT *
                        FROM Match
                        WHERE Match_Winner == 7;""", conn)
MI_wins

# Check details of all the matches won by Mumbai Indians in last two seasons
MI_S8_S9 = pd.read_sql("""SELECT *
                        FROM Match
                        WHERE Match_Winner == 7 and Season_Id IN (8,9);""", conn)
MI_S8_S9

new_teams = pd.read_sql("""SELECT *
                        FROM Team
                        WHERE Team_Name LIKE 'De%';""", conn)
new_teams

# Check the minimum and maximum win_margin of all the matches 
min_max_margin = pd.read_sql("""SELECT MIN(Win_Margin), MAX(Win_Margin)
                        FROM Match;""", conn)
min_max_margin

















# Import dataset
from google.colab import files
file = files.upload()


# Connect with sqlite database
# Import necessary libraries
import sqlite3

database = 'database.sqlite'

conn = sqlite3.connect(database)
print('Opened data successfully')

# Read SQL query for getting all the tables of database into a dataframe
import pandas as pd
tables = pd.read_sql("""SELECT * 
                    FROM sqlite_master
                    WHERE type='table';""", conn)
tables

# Read Table from the database into dataframe
matches = pd.read_sql("""SELECT *
                        FROM Match;""", conn)

matches.head()

"""**Conclusion -**

- 12 Numeric features (Integer and Numeric) and 1 categorical feature (Text)
- 3 columns with null values
"""

# Get the Average Win Margin of all the winning teams for Season 9
result1 = pd.read_sql("""SELECT AVG(Win_Margin), Match_Winner
                        FROM Match
                        WHERE Season_Id == 9
                        GROUP BY Match_Winner
                        ORDER BY AVG(Win_Margin);""", conn)
result1

# Get the count of the venues for Season 9
result2 = pd.read_sql("""SELECT COUNT(DISTINCT Venue_Id)
                        FROM Match
                        WHERE Season_Id == 9;""", conn)
result2

# Get the Minimum, Maximum and Average Win Margin
# Also get the total number of players who have received man of the match throughout all the seasons
result3 = pd.read_sql("""SELECT MIN(Win_Margin), Max(Win_Margin), Avg(Win_Margin), COUNT(DISTINCT(Man_of_the_Match))
                        FROM Match;""", conn)
result3

# Return total of win_margins for all the winners in season 9
result4 = pd.read_sql("""SELECT SUM(Win_Margin)
                        FROM Match
                        WHERE Season_Id == 9;""", conn)
result4

















# Import dataset
from google.colab import files
file = files.upload()


# Connect with sqlite database
# Import necessary libraries
import sqlite3

database = 'database.sqlite'

conn = sqlite3.connect(database)
print('Opened data successfully')

# Read SQL query for getting all the tables of database into a dataframe
import pandas as pd
tables = pd.read_sql("""SELECT * 
                    FROM sqlite_master
                    WHERE type='table';""", conn)
tables

# Read Table from the database into dataframe
matches = pd.read_sql("""SELECT *
                        FROM Match;""", conn)

matches.head()

"""**Conclusion -**

- 12 Numeric features (Integer and Numeric) and 1 categorical feature (Text)
- 3 columns with null values
"""

# Get the Average Win Margin of all the winning teams for Season 9
result1 = pd.read_sql("""SELECT AVG(Win_Margin), Match_Winner
                        FROM Match
                        WHERE Season_Id == 9
                        GROUP BY Match_Winner
                        ORDER BY AVG(Win_Margin);""", conn)
result1

# Get the count of the venues for Season 9
result2 = pd.read_sql("""SELECT COUNT(DISTINCT Venue_Id)
                        FROM Match
                        WHERE Season_Id == 9;""", conn)
result2

# Get the Minimum, Maximum and Average Win Margin
# Also get the total number of players who have received man of the match throughout all the seasons
result3 = pd.read_sql("""SELECT MIN(Win_Margin), Max(Win_Margin), Avg(Win_Margin), COUNT(DISTINCT(Man_of_the_Match))
                        FROM Match;""", conn)
result3

# Return total of win_margins for all the winners in season 9
result4 = pd.read_sql("""SELECT SUM(Win_Margin)
                        FROM Match
                        WHERE Season_Id == 9;""", conn)
result4


















# Import Dataset
from google.colab import files
uploaded = files.upload()

# Import Necessary Libraries
import numpy as np
import pandas as pd
import sqlite3

# Setup connection with database 
# And display all tables inside the database
database = 'database.sqlite'

conn = sqlite3.connect(database)

tables = pd.read_sql("""SELECT *
                        FROM sqlite_master
                        WHERE type='table'""", conn)

tables

# Check how Inner join works
joined_city = pd.read_sql("""SELECT c.Country_Id, c.Country_Name, ci.City_Name
                            FROM country c
                            INNER JOIN city ci
                            ON c.Country_Id == ci.Country_id""", conn)
joined_city

# Check how Outer join works
joined_left = pd.read_sql("""SELECT *
                            FROM player
                            LEFT JOIN season
                            ON player.Player_Id == season.Man_of_the_Series""", conn)
joined_left

# Check how Cross join works
joined_cross = pd.read_sql("""SELECT c.Country_Id, c.Country_Name, ci.City_Name
                            FROM country c
                            CROSS JOIN city ci""", conn)
joined_cross

# Check how Union Clause works
union = pd.read_sql("""SELECT Player_Name 
                      FROM player
                      UNION
                      SELECT Team_Name
                      FROM team""", conn)

union
























# Import Dataset
from google.colab import files
uplaoded = files.upload()

# Import necessary libraries
import pandas as pd
import numpy as np
from datetime import datetime

# Setup a connection with database
# and print all the tables inside it
import sqlite3

database = 'database.sqlite'

conn = sqlite3.connect(database)

tables = pd.read_sql("""SELECT * 
                    FROM sqlite_master
                    WHERE type='table';""", conn)
tables

# Aliasing 
match_details = pd.read_sql('''SELECT Season_Id, Match_Id,  
                              v.Venue_Name, c.City_Name, t.Team_Name AS Winner 
                              FROM Match
                              INNER JOIN Venue AS v ON match.Venue_Id == v.Venue_Id
                              INNER JOIN City AS c ON v.City_Id == c.City_Id
                              INNER JOIN Team AS t ON match.Match_Winner == t.Team_Id;''', conn)

match_details



















