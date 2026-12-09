import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, TextBox

import numpy as np
import tkinter as tk

import function

from pathlib import Path

# Constants
sliderMinVal = -10
sliderMaxVal = 10
sliderDefaultVal = 0
defaultExpression = 'sin(x)'
maxPoints = 100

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

# Create a TextLabel
pointLabel = ax.text(0.01, 0.99, "",
   ha='left',
   va='top',
   transform=ax.transAxes,
   fontsize=10,
   color="black",
   bbox=dict(
      boxstyle="round,pad=0.4",
      fc="white",
      ec="black",
      alpha=0.9
   )
)

# Generate & plot the initial data
x = np.linspace(ax.get_xlim()[0], ax.get_xlim()[1], maxPoints)
y = np.broadcast_to(function.evaluateAtX(x, text_box.text), x.shape) # Broadcast_to converts scalar constant expression to an array
graph, = ax.plot(x, y, 'b')
tangentLine, = ax.plot(slider.val, function.evaluateAtX(slider.val, text_box.text), '--g')
tangentPoint, = ax.plot(slider.val, function.evaluateAtX(slider.val, text_box.text), 'bo')

# Update graph when user zoomed in or out
def update_graph():
   graph.set_data([], []) # Emptying the graph before checking if the new equation is valid
   tangentPoint.set_data([], [])
   tangentLine.set_data([], [])
   pointLabel.set_text("")

   x = np.linspace(ax.get_xlim()[0], ax.get_xlim()[1], maxPoints)
   y = np.broadcast_to(function.evaluateAtX(x, text_box.text), x.shape)
   pointX = slider.val
   pointY = function.evaluateAtX(pointX, text_box.text)
   m = function.getDerivative(pointX, text_box.text)
   tangentX = np.linspace(ax.get_xlim()[0], ax.get_xlim()[1], maxPoints)
   tangentY = m * (x - pointX) + pointY

   graph.set_data(x, y)
   tangentPoint.set_data([pointX], [pointY])
   tangentLine.set_data(tangentX, tangentY)
   pointLabel.set_text(f"({pointX:.2f}, {pointY:.2f}), m={m:.2f}")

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