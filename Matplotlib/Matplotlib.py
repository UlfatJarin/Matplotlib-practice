#pip3 install matplotlib

#for test
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [2, 4, 6])
plt.title("Matplotlib on Python 3.13.7")
plt.show()


x=[1,2,3,4]
y=[10 ,20 ,15 ,25]
plt.plot(x,y)
plt.show()

##key terms
# data point
#   x axis = horizontal (input)
#   y axis = vertical (output)

#figure - white canvus / window
#axes - graph box
#plot - lines
#marker - point 
#line style - {-  --  .. }
#color 
#legend - meaning of color or line 
#lable - explane what x, y axis do 
#tiltle -
#grid -
# function 
# method -
#parameter -
#keyword , argument 
#object oriented API -
#DPI- dots per inch
#backend- 
  

x=['Mon', 'Tues', 'Wed' , 'Thur', 'Fri']
y=[10, 15, 7, 20, 12]

plt.plot(x, y)
plt.title('Bakery Sales This Week!')

plt.xlabel('Day of the week')
plt.ylabel('Sales per day')

plt.show()

#Matplotlib OOAPI


