import tkinter as tk
from tkinter import messagebox
import requests


def get_universities():
    province = province_entry.get().strip()

    if not province:
        messagebox.showwarning("Warning", "لطفاً نام استان را وارد کنید.")
        return

    url = "http://universities.hipolabs.com/search"

    params = {
        "country": "Iran"
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()

        universities = response.json()
        filtered = []
       
        for university in universities:
          state = university.get("state-province")
       
          if state and state.strip().lower() == province.lower():
            filtered.append(university)
       
        if not filtered:
          messagebox.showinfo(
         "Result",
         "دانشگاهی برای این استان پیدا نشد."
                   )
          return
        root.withdraw()

        window=tk.Toplevel(root)
        window.title("universities")
        window.geometry("600x500")
        label = tk.Label(window, text=f"دانشگاه‌های استان {province}")
        label.pack(pady=10)
        listbax=tk.Listbox(window,width=70,height=15)
        listbax.pack(pady=10)

        for university in filtered:
           listbax.insert(tk.END,university.get("name" , "Unknown"))

        def show_Info():
                 Info_window=tk.Toplevel(window)
                 Info_window.title("University Information")
                 Info_window.geometry("600x500")
                 text=tk.Text(Info_window,width=50,height=20)
                 text.pack(padx=10,pady=10)

                 for university in filtered:
                   name= university.get("name" , "Unknown")
                   state= university.get("state-province" , "Unknown")
                   web_pages=university.get("web_pages",[])
                   text.insert(tk.END , f"نام دانشگاه:{name}\n")
                   text.insert(tk.END,f"نام استان:{state}\n")
                   text.insert(tk.END , f"آدرس اینترنتی:{web_pages}\n")
                   for web_page in web_pages:
                       text.insert(tk.END , f"{web_pages}\n")
                       text.insert(tk.END, "-"*60 + "\n")
        return_button=tk.Button(window,text="Return" , command=show_Info)
        return_button.pack(pady=10)
    except requests.exceptions.RequestException as e:
            messagebox.showerror(  "Error",  f"خطا در دریافت اطلاعات:\n{e}")


root=tk.Tk()
root.title("Iran Universities")
root.geometry("600x500")

label = tk.Label(root , text="نام استان مورد نظر را وارد کنید")
label.pack(pady=20)

province_entry = tk.Entry(root, width=40)
province_entry.pack()

show_button= tk.Button(root , text="Show" , command=get_universities)
show_button.pack(pady=20)
root.mainloop()



        













