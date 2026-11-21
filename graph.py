import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
import numpy as np
import math

# Constants
sliderMinVal = 0
sliderMaxVal = 5
sliderDefaultVal = (sliderMinVal + sliderMaxVal)/2
a = -0.5
k = 1
d = -math.pi/4
c = 0

# Function to update the plot based on the slider value
def update_plot(val):
   pointX = slider.val
   pointY = a * math.sin(k * (pointX - d)) + c

   m = a * math.cos(k * (pointX - d)) + c
   tangentX = np.linspace(0, 2 * math.pi, 100)
   tangentY = m * (tangentX - pointX) + pointY
   ax.cla()
   ax.grid()
   ax.plot(pointX, pointY, 'ro')
   ax.plot(tangentX, tangentY, '--b')
   ax.plot(x, y, '-g')
   fig.canvas.draw_idle()

# Create a figure and axes
fig, ax = plt.subplots()
# ax.set(xlabel='time (s)', ylabel='voltage (mV)',
#        title='Graph')
ax.grid()
plt.subplots_adjust(bottom=0.25)

# Generate & plot the initial data
x = np.linspace(0, 2 * math.pi, 100)
y = a * np.sin(k * (x - d)) + c

# Create a Slider
ax_slider = plt.axes([0.1, 0.1, 0.65, 0.03], facecolor='lightgoldenrodyellow')
slider = Slider(ax_slider, 'X-Value of Point', sliderMinVal, sliderMaxVal, valinit=sliderDefaultVal)
update_plot(slider.val) 

# Connect the Slider to the update function
slider.on_changed(update_plot)

plt.show()

# t = np.arange(-2.0, 2.0, 0.001)
# l, = ax.plot(t, np.zeros_like(t), lw=2)

# def submit(expression):
#     """
#     Update the plotted function to the new math *expression*.

#     *expression* is a string using "t" as its independent variable, e.g.
#     "t ** 3".
#     """
#     ydata = eval(expression, {'np': np}, {'x': x})
#     l.set_ydata(ydata)
#     ax.relim()
#     ax.autoscale_view()
#     plt.draw()


# axbox = fig.add_axes((0.1, 0.05, 0.8, 0.075))
# text_box = TextBox(axbox, "Evaluate", textalignment="center")
# text_box.on_submit(submit)
# text_box.set_val("t ** 2")  # Trigger `submit` with the initial string.