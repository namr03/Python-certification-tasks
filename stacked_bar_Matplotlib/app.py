import matplotlib.pyplot as plt
from data import polls

poll_titles = [poll[0] for poll in polls]
poll_men = [poll[1] for poll in polls]
poll_women = [poll[2] for poll in polls]

poll_x_coords = range(len(polls))

figure = plt.figure(figsize = (6,6), linewidth = 2)
figure.subplots_adjust(bottom=0.35)
axes =figure.add_subplot()

man_plot = axes.bar(
    poll_x_coords,
    poll_men,
)

woman_plot = axes.bar(
    poll_x_coords,
    poll_women,
    bottom=poll_men,
)

axes.legend((man_plot, woman_plot),("Man", "Women"))

plt.xticks(poll_x_coords, poll_titles, rotation = 30, ha = 'right')

figure.savefig("poll_figure.png", bbox_inches = 'tight', edgecolor = 'black')

