import matplotlib.pyplot as plt

# save as png , svg, pdf ,jpg
 
# savefig('filename.extension' , dpi =value ,bbox_inches = 'tight')
#      name+ format = plot.png, graph.png
#      dip value=(dots per inch) image resolution #300 is high resulosion
#      bbox'tight' = white space cut korbe

x= [1,2,3,4]
y=[10,20,15, 25]

plt.plot(x,y, color ='blue' , marker='o')
plt.title('Simple Line Plot')
plt.xlabel('X axis')
plt.ylabel('Y axis')

plt.savefig('line_plot.png', dpi= 300, bbox_inches ='tight')# always before show()
plt.show()

