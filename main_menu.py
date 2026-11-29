import tkinter as tk
import driver as driver
import actors_record as a
import movie_record as mv
import cast_record as c
import award_record as aw
import reports_view as rv

def main_menu(frame):
    driver.clear_frame(frame)

    main_text = tk.Label(frame, text="Movies and Actors DB App", background="#f7eed5", font=("Futura", 55, 'bold'), foreground="#c7b332")
    sub_text = tk.Label(frame, text="What would you like to do?", background="#f7eed5", font=("Futura", 35, 'italic'), foreground="#c7b332")
    actors = tk.Button(frame, text="Manage\nActor Records", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: a.actors_main_menu(frame=frame))
    movies = tk.Button(frame, text="Manage\nMovie Records", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: mv.movie_menu(frame=frame))
    casts = tk.Button(frame, text="Manage\nCast Records", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: c.casts_main_menu(frame=frame))
    awards = tk.Button(frame, text="Manage\nAward Records", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: aw.awards_main_menu(frame=frame))
    reports = tk.Button(frame, text="View Reports", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: rv.report_main_view(frame=frame))

    main_text.place(relx=0.5, rely=0.1, anchor="center")
    sub_text.place(relx=0.5, rely=0.2, anchor="center")
    actors.place(relx=0.26, rely=0.38, anchor="center", relwidth=0.45, relheight=0.2)
    movies.place(relx=0.74, rely=0.38, anchor="center", relwidth=0.45, relheight=0.2)
    casts.place(relx=0.26, rely=0.62, anchor="center", relwidth=0.45, relheight=0.2)
    awards.place(relx=0.74, rely=0.62, anchor="center", relwidth=0.45, relheight=0.2)
    reports.place(relx=0.5, rely=0.86, anchor="center", relwidth=0.93, relheight=0.2)
