import tkinter as tk
from tkinter import messagebox
from tkinter import *
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")
if not SENDER_EMAIL or not SENDER_PASSWORD:
    raise ValueError("Email credentials are not configured.")

def send_email():
    recipient_email = email_entry.get()

    if not recipient_email:
        messagebox.showerror("Error", "Please enter a valid email address.")
        return

    try:
        # Read content from final.txt
        import ast                     
        body=''''''
        with open('final.txt', 'r') as f:
            k = f.read()
        dictn=ast.literal_eval(str(k))
        nam=list(dictn.keys())
        prce=list(dictn.values())
        for i in range(7):
            body+=f'{nam[i]} : {prce[i]}'
            body+='\n'
        body+='\nThis Provided Link Below is a Step-by-Step Instruction to Build your Dream PC:\n'
        body+='https://www.youtube.com/watch?v=s1fxZ-VWs2U\n'
        body+='\nKind Regards,\nPC Part Picker'
        # Prepare the email
        message = MIMEMultipart()
        message["From"] = SENDER_EMAIL
        message["To"] = recipient_email
        message["Subject"] = "PC Part Picker List"
        message.attach(MIMEText(body, "plain"))

        # Send the email
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, recipient_email, message.as_string())

        messagebox.showinfo("Success", f"Email sent successfully to {recipient_email}!")
        root.destroy()

    except FileNotFoundError:
        messagebox.showerror("Error", "The file 'final.txt' was not found.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

root = tk.Tk()
root.geometry('780x500')
root.title("Email Sender")
new_logo = PhotoImage(file="logonew1.png")
image_label = tk.Label(root, image=new_logo)
image_label.pack(pady=30)
tk.Label(root, text="Enter your email address:", font=("Times New Roman", 28)).pack(pady=20)
email_entry = tk.Entry(root, font=("Arial", 16), width=30)
email_entry.pack(pady=20)
send_button = tk.Button(root, text="Send Email", font=("Arial Black", 15),width=10, command=send_email)
send_button.pack(pady=20)
root.mainloop()