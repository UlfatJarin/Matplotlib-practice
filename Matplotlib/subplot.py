import matplotlib.pyplot as plt

#plt.subplot(nrows , ncols , index)

x=[1,2,3,4]
y=[10,20,15,25]

plt.subplot(1,2,1) #1row, 2column, 1st subplot
plt.plot(x,y)
plt.title('line chart')

plt.subplot(1,2,2) # 1row, 2column , 2nd suplot
plt.bar(x,y)
plt.title('Bar Chart')

plt.tight_layout()
plt.show()


#plt.tight_layout()- auto adjustment 

#fig , ax =plt.subplots(nrows, ncols,figsize=(width, height))
fig , ax =plt.subplots(1,2, figsize =(10,5))
x =[1,2,3,4]
y=[10,20, 15, 25]

ax[0].plot(x,y)
ax[0].set_title('line Plot')

ax[1].bar(x,y ,color='green')
ax[1].set_title('Bar Chart')

fig.suptitle('COmparison of Line and Bar Charts')

plt.tight_layout()
plt.show()




