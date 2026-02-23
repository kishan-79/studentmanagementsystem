import tkinter as tk
from tkinter import messagebox


def submit_data():
    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()

    if name and age and course:
        text_box.insert(tk.END,
                        f"Name: {name}\nAge: {age}\nCourse: {course}\n\n")
    else:
        messagebox.showwarning("Input Error", "Please fill all fields")

def update_age(val):
    age_entry.delete(0, tk.END)
    age_entry.insert(0, val)

def delete_data():
    text_box.delete("1.0", tk.END)
    messagebox.showinfo("Deleted", "Data deleted successfully")




obj = tk.Tk()
obj.title('Student')
obj.geometry('400x500')

tk.Label(obj, text="Student Management System",
         font=('Arial', 14, 'bold')).pack(pady=10)



name_frame = tk.Frame(obj)
name_frame.pack(pady=5)

tk.Label(name_frame, text="Name", width=10, anchor='w').pack(side="left")
name_entry = tk.Entry(name_frame, width=25)
name_entry.pack(side="left")



age_frame = tk.Frame(obj)
age_frame.pack(pady=5)

tk.Label(age_frame, text="Age", width=10, anchor='w').grid(row=0, column=0)

age_entry = tk.Entry(age_frame, width=25)
age_entry.grid(row=0, column=1, padx=5)

age_scale = tk.Scale(age_frame, from_=0, to=100,
                     command=update_age, orient=tk.HORIZONTAL, length=150)
age_scale.grid(row=1, column=1, pady=5)


course_frame = tk.Frame(obj)
course_frame.pack(pady=5)

tk.Label(course_frame, text="Course", width=10, anchor='w').pack(side='left')
course_entry = tk.Entry(course_frame, width=25)
course_entry.pack(side="left")


submit_btn = tk.Button(obj, text="Submit", command=submit_data)
submit_btn.pack(pady=10)


text_box = tk.Text(obj, height=10, width=40)
text_box.pack(pady=10)



delete_btn = tk.Button(obj, text="Delete", command=delete_data)
delete_btn.pack(pady=10)


