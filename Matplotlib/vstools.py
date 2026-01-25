import matplotlib.pyplot as plt
## bar chart

#plt.bar(x-axis, y-axis, color = 'color name', width =value , label ='label name')
 
product = ['A','B', 'C', 'D']
sales =[1000, 1500, 800, 1200]

plt.bar(product , sales ,color='orange', label="Sales 2025")
plt.xlabel('Product')
plt.ylabel('Sales')
plt.title('Product Sale Comparison')
plt.legend()
plt.show()


#Pie chart

#plt.pie(values , lables , color , autopct ='%1.1f%%')
# 1.1f means i digit before decimal 1 digit after
#%% means % sign show korbe

regions=['North', 'South', 'East',' West' ]
revenue =[3000, 2000, 1500, 1000]

plt.pie(revenue , labels= regions, autopct='%1.1f%%' , colors=['gold', 'skyblue','lightgreen','coral'])
plt.title('Revenue Contribution By Region')
plt.legend()

plt.show()


#Histogram
#plt.hist(data, bins = number_of_bins , color = ' colorname' , edgecolor = 'black)
# height of bar = No of student in the row 


scores= [ 45, 67, 89, 56, 78, 88, 92, 60, 74, 81, 59, 66, 75, 82, 90, 85, 70, 73, 68, 77]
plt.hist(scores, bins =5, color='pink', edgecolor='black')
plt.xlabel('Score Range')
plt.ylabel('Number of students')
plt.title('Score Distribution of Students')

plt.show()


#Scatter
#plt.scatter[ x,y, color ='' , marker='',  label='']

hours_studies = [ 1,2,3,4,5,6,7,8]
result =[50,55,60,65, 70, 75, 80, 85]

plt.scatter(hours_studies, result, color='red', marker='^' , label='Student Data')
plt.xlabel('Hours Studied')
plt.ylabel('Exam Score')
plt.title('Relationship between Study Time and exam Score')
plt.legend()
plt.grid(True)
plt.show()


# in two class

plt.scatter([1,2,3,4], [50, 65 , 45, 80], color='blue', marker='o' , label='class A')#g1
plt.scatter([1,2,3,4], [55, 70 , 40, 70], color='orange', marker='o' , label='class A')#g1


plt.xlabel('Hours Studied')
plt.ylabel('Exam Score')
plt.title('Comparison of Two classes')
plt.legend()
plt.grid(True)
plt.show()
