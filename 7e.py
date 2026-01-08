from bokeh.plotting import figure, output_file, show
from bokeh.models import Label
x=[1,2,3,4,5]
y=[2,4,6,8,10]
output_file("line_plot.html")
p=figure(title="line",x_axis_label="x",y_axis_label="y")
p.line(x,y,line_color="blue",line_width=2)
annotations=Label(x=3,y=6,text="implement",text_font_size="10pt")
p.add_layout(annotations)
p.legend.location="top_left"
p.legend.click_policy='hide'
show(p)