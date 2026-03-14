import requests
import tkinter as tk

root = tk.Tk()
root.title("Top Highest Rated TV Shows")
root.minsize(300, 400)

label = tk.Label(root, text="Top Highest Rated TV Shows",fg="darkred", font=("Arial", 14, "bold"))
label.pack()



result_label = tk.Label(root, text="", justify="left", fg="darkblue", font=("Arial",12))
result_label.pack()


def show_top_series():
    url = "https://api.tvmaze.com/shows"

    response = requests.get(url)
    data = response.json()

    result_text = ""

    for show in data:
        if show["rating"]["average"] is not None and show["rating"]["average"] > 8.5:
            result_text += show["name"] + "\n"

    result_label.config(text=result_text)

show_top_series()

root.mainloop()
