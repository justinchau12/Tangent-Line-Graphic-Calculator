import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, TextBox
import numpy as np
import tkinter as tk
from pathlib import Path
import function

# Constants
sliderMinVal = -10
sliderMaxVal = 10
sliderDefaultVal = 0
defaultExpression = 'sin(x)'

# Create a figure and axes
fig, ax = plt.subplots(num='Tangent Line Graphic Calculator')
ax.grid()
plt.subplots_adjust(bottom=0.25)

# Set toolbar icon
icon_path = Path(__file__).parent / "assets" / "icon.png"
root = fig.canvas.manager.window
icon = tk.PhotoImage(file=str(icon_path))
root.iconphoto(True, icon)
root._icon = icon

# Create a TextBox
axbox = fig.add_axes((0.1, 0.05, 0.8, 0.075))
text_box = TextBox(axbox, "y = ", textalignment="center")
text_box.set_val(defaultExpression)

# Create a Slider
ax_slider = fig.add_axes([0.15, 0.15, 0.65, 0.03], facecolor='lightgoldenrodyellow')
slider = Slider(ax_slider, 'X-Value of Point', sliderMinVal, sliderMaxVal, valinit=sliderDefaultVal)

# Functino to evaluate corresponding y-value(s)
def evaluateAtX(xValue, expression):
   try:
      yValue = eval(expression, {'x': xValue} | function.getSafeFunctions())
   except SyntaxError:
      yValue = np.empty_like(x)
   return yValue

# Generate & plot the initial data
x = np.linspace(ax.get_xlim()[0], ax.get_xlim()[1], 100)
graph, = ax.plot(x, evaluateAtX(x, text_box.text), 'b')
tangentLine, = ax.plot(slider.val, evaluateAtX(slider.val, text_box.text), '--g')
tangentPoint, = ax.plot(slider.val, evaluateAtX(slider.val, text_box.text), 'bo')

# Update graph when user zoomed in or out
def update_graph():
   x = np.linspace(ax.get_xlim()[0], ax.get_xlim()[1], 100)
   y = evaluateAtX(x, text_box.text)
   pointX = slider.val
   pointY = evaluateAtX(pointX, text_box.text)
   m = function.getDerivative(pointX, text_box.text)
   tangentX = np.linspace(ax.get_xlim()[0], ax.get_xlim()[1], 100)
   tangentY = m * (x - pointX) + pointY

   graph.set_data(x, y)
   tangentPoint.set_data([pointX], [pointY])
   tangentLine.set_data(tangentX, tangentY)

   fig.canvas.draw_idle()

# Connecting update_graph function to components
def on_lims_change(event_ax):
   update_graph()

ax.callbacks.connect('xlim_changed', on_lims_change)
ax.callbacks.connect('ylim_changed', on_lims_change)

def onTextChange(expression):
   update_graph()

text_box.on_text_change(onTextChange)
text_box.on_submit(onTextChange)

def on_changed(val):
   update_graph()

slider.on_changed(on_changed)

plt.show()