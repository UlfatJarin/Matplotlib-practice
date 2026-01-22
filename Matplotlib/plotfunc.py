import matplotlib.pyplot as plt

#plt.plot(x,y ,color='' , linestyle='' ,linewidth=value ,marker='symbol')
#plt.xlabel('test')
#plt.ylabel('test')
#plt.title('text')
#plt.legend(loc)
#  - locaton - uper left -top left corner
#            - lower right - bottom right
# corner
#            - fontsixe 
# pltgrid(color ='' , linestyle=':' , linewidth= value)
# limit set -- plt.xlim(start , end)

months=[1,2,3,4]
sales=[1000,1500,1200,1800]

plt.title("Monthly Sales Data Report")
plt.plot(months,sales,color='blue',linestyle='--',linewidth=2 ,marker='o',  label='2025 sales data')

plt.xlabel("Months")
plt.ylabel("sales per month")

plt.legend(loc='upper left', fontsize=12)
plt.grid(color='gray',linestyle=":" ,linewidth= 1)

plt.xlim(1,4)
plt.ylim(0, 2000)

plt.xticks([1,2,3,4], ['M1', 'M2','M3','M4']) # replace 1, 2,3 4

plt.show()

