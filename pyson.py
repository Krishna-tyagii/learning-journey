#Ques-1 - Print reverse of a number.


# cheetah=121
# ori=121
# rev=0
# while ori>0:
#     digit = ori%10
    
#     rev = (rev*10)+digit
#     ori=ori//10
# print(rev)

# if rev==cheetah:
#     print("true")
# else:
#     print("false")


# import numpy as np
# a=np.array([[1,2,3,4,5,6,7],
#             [1,2,3,4,4,5,6]])
# print(a)

# import numpy as np
# a=np.arange(2,10,3)
# print(a)

# import numpy as np

# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])

# c = np.hstack((a, b))


# print(c)


# import numpy as np
# print(np.arange(1,10,1))
# print(np.linspace(0,10,2))
# print(np.eye(3))

# arr = np.array([1, 2, 3, 4, 5, 6]).reshape(2, 3)
# print(arr)
# a=np.array([1,2,3,4])
# b=np.array([2,23,4,5])
# # print(np.concatenate((a,b)))
# # print(np.vstack((a,b)))
# # print(np.split(a,2))
# print(np.append(a,[1,2,3,4,5,6,6,7]))
# Dice roll (10 throws)



# print(np.random.randint(0, 100, (3, 3)))

# np.random.choice(['H', 'T'], size=5, p=[0.7, 0.3])

# # Choice without repetition (like a lottery)
# np.random.choice(np.arange(1, 50), 6, replace=False)

# # Random array, then mean and std
# x = np.random.normal(100, 15, 1000)
# print(x.mean(), x.std())
# print(np.random.choice(['H', 'T'], size=5, p=[0.7, 0.3]))



# import numpy as np
# np.random.seed(41)
# print(np.random.rand(3))
# rng = np.random.default_rng(42)

# print(rng.random(3))    

# import scipy as sp
# import numpy as np
# dense = np.array([[1, 0, 0, 2], [0, 4, 1, 0], [0, 0, 5, 0]])
# sparse = sp.sparse.lil_array(dense)
# print(dense.max())

# print(sparse.mean())

# import pandas as pd
# data = {
#     "Name": ["A", "B", "C", "D"],
#     "Age": [20, 21, None, 22],
#     "Marks": [85, 90, 88, None]
# }

# df = pd.DataFrame(data)
# print(df)



# import pandas as pd
# data = [111,112,113,114,115]
# series = pd.Series(data , index =[ 'a', 'b', 'c', 'd', 'e'])
# print(series.loc['a'])

# import pandas as pd
# data = [111,112,113,114,115]
# series = pd.Series(data , index =[ 'a', 'b', 'c', 'd', 'e'])
# series.loc['a'] = 100
# print(series.iloc[1])

# import pandas as pd
# data = [111,112,113,114,115]
# series = pd.Series(data , index =[ 'a', 'b', 'c', 'd', 'e'])
# print(series[series >=113])

# import pandas as pd
# caloris = {"day1" :1200 ,"day2" : 1500 , "day3" : 1800}
           
# series = pd.Series(caloris)
# series.iloc[2]= 2000
# print(series[series >=1500])


# import pandas as pd
# data = {"Name": ["A", "B", "C", "D"], "Age": [20, 21, None, 22], 
#         "Marks": [85, 90, 88, None]}
# df = pd.DataFrame(data , index = ['a', 'b', 'c', 'd'])
# print(df.iloc[0])


# import pandas as pd
# data = {"Name": ["A", "B", "C", "D"], "Age": [20, 21, None, 22], 
#         "Marks": [85, 90, 88, None]}
# df = pd.DataFrame(data)
# df["job"] = ["Engineer", "Doctor", "Teacher", "Lawyer"]
# abc =pd.DataFrame([{"Name": "abc","Age":"22","Marks":"22","job":"nigga"},
#                    {"Name": "abcd","Age":"222","Marks":"222","job":"dnigga"}], index=[4, 5])
# df =pd.concat([df, abc])
# print(df)

# import pandas as pd
# df=pd.read_csv("easy_students_data.csv")
# print(df.to_string())

# import pandas as pd
# df=pd.read_csv("easy_students_data.csv",index_col="Name")
# print(df["Name"].to_string())
# print(df["City"].to_string())
# print(df[["City", "Score"]].to_string())
# print(df.iloc[0:2, 1:3].to_string())
# person =input("enter a person's name: ")
# try:
#         print(df.loc[person])
# except KeyError:
#         print("Person not found.")
# print(df[df["City"] == "New York"])


#aggregate functions
# import pandas as pd
# print(df.mean(numeric_only=True))
# print(df.min(numeric_only=True))
# print(df.max(numeric_only=True))
# print(df.sum(numeric_only=True))
# print(df.count(numeric_only=True))


#Data cleaning

# import pandas as pd
# df=df.drop(columns=['City' , 'Score'])

# df=df.dropna(subset=['City'])

# df =df.fillna({'City': 'Unknown', 'Score': 0})
# df["City"] = df["City"].replace({"Delhi": "Unknown"})

# df["City"]=df["City"].str.lower()

# df["Subject"]=df["Subject"].astype(str)
# print(df.to_string())

# import matplotlib.pyplot as plt
# import numpy as np

# x=np.array([1, 2, 3, 4, 5])
# y1=np.array([2, 4, 6, 8, 10])
# y2=np.array([1, 3, 5, 7, 9])
# y3=np.array([5, 4, 3, 2, 1])

# style = {
#     'linestyle': '-',
#     'marker': '.',
#     'markersize': 1,
#     'markerfacecolor': 'yellow',
#     'markeredgecolor': 'pink',
#     'markeredgewidth': 2
# }
# plt.tick_params(axis="both", colors="pink")
# plt.title("meow",fontsize=20,color="orange", fontweight="bold", style="italic")
# plt.plot(x, y1, **style)
# plt.plot(x, y2, **style)
# plt.plot(x, y3, **style)
# plt.xticks(x)
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# x=np.array([1, 2, 3, 4, 5])
# y=np.array([2, 4, 6, 8, 10])

# plt.grid(axis='x',linewidth=2 ,color ='pink',linestyle='--')
# plt.plot(x,y)
# plt.show()



# import matplotlib.pyplot as plt
# import numpy as np

# categories = ['A', 'B', 'C', 'D', 'E']
# values =np.array([10, 15, 7, 12, 9])
# colors = ['red', 'blue', 'green', 'orange', 'purple']

# plt.pie(values, labels=categories,autopct="%1.1f%%",colors=colors, startangle=90)
# plt.show()

# import matplotlib.pyplot as plt
# x=[1,2,3,4,5]
# y=[2,4,6,8,10]

# plt.scatter(x,y,color='blue',marker='o',s=100,edgecolor='black')
# plt.title("Scatter Plot")
# plt.xlabel("X Values")
# plt.ylabel("Y Values")
# plt.show()

import matplotlib.pyplot as plt

import numpy as np
scores=np.random.normal(loc=75,scale=10,size=100)
scores = np.clip(scores, 0, 100)
plt.hist(scores,bins=10 ,edgecolor='black',color='blue',alpha=0.7)
plt.title("Distribution of Student Scores")
plt.xlabel("Scores")    
plt.ylabel("Number of Students")
plt.show()