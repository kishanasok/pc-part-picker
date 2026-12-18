import tkinter as tk
from tkinter import *
from tkinter import ttk,messagebox
import csv
import mysql.connector
import os

# Create the main application window
root = tk.Tk()
root.title("PC Part Picker")

# Set the window size
root.geometry("1280x708+0+0")

# Load and display the image
new_logo = PhotoImage(file="logonew.png")
image_label = tk.Label(root, image=new_logo)
image_label.pack(pady=30)
parts=['CPU','MOTHERBOARD','RAM','GPU','STORAGE','CASE','PSU']
finallist=[]
link=[]
total_cost=0

#information page
def info():
    info_window = tk.Toplevel(root)
    info_window.title("About PC Part Picker")
    info_window.geometry("600x360")
    about_text = """This Program PC Part Picker provides
computer part selection, compatibility,
and pricing guidance for do-it-yourself
computer builders.

Assemble your virtual part lists with PC
Part Picker and we'll provide compatibility
guidance with up-to-date pricing."""
    
    ah=tk.Label(info_window, text='ABOUT PC PART PICKER', font=("Arial Black",20), justify="center")
    ah.pack(pady=20)
    about_label = tk.Label(info_window, text=about_text, font=("Arial", 15), justify="center")
    about_label.pack(pady=20)
    name=tk.Label(info_window, text='Made by Kishan Kumar', font=('Times New Roman',12),justify='right',anchor='e')
    name.pack(fill='both',padx=15,pady=10)

#Guide Page
def guide():
    guide_window = tk.Toplevel(root)
    guide_window.title("PC BUILDER GUIDE")
    guide_window.geometry("650x600")
    guide_text = """
1.Set Your Budget:
Determine how much you’re willing to spend.

2.Choose a CPU:
Pick a processor that suits your needs (e.g., Intel or AMD). 

3.Select a Motherboard:
Match it with your CPU’s socket and desired features. 

4.Pick RAM:
Choose compatible memory with enough capacity (8GB, 16GB, or 32GB) and speed.

5.Choose a GPU:
For gaming or heavy graphics, pick a dedicated GPU. 

6.Select Storage:
Get an SSD for speed and an HDD for extra storage. Aim for at least 500GB.

7.Pick a Power Supply (PSU):
Ensure it has enough wattage and is compatible with your components.

8.Choose a Case:
Select a case that fits your motherboard and GPU.

9.Assemble Your PC:
Follow guides or get help to build your computer."""
    
  
    g=tk.Label(guide_window, text='PC BUILDER GUIDE', font=("Arial Black",20), justify="center")
    g.pack(pady=5)
    guide_label = tk.Label(guide_window, text=guide_text, font=("Arial", 12), justify="left")
    guide_label.pack(pady=5)
    name=tk.Label(guide_window, text='Made by Kishan Kumar', font=('Times New Roman',12),justify='right',anchor='e')
    name.pack(fill='both',padx=15,pady=10)

#Admin control panel
def control():
    builder12 = tk.Toplevel(root)  
    builder12.geometry('900x450')
    builder12.title("Admin Control Panel")
    g=tk.Label(builder12, text='ADMIN CONTROL INTERFACE', font=("Arial Black",29), justify="center")
    g.pack(pady=5)
    button_frame = tk.Frame(builder12)
    button_frame.pack(pady=20)
    def button1a():
        os.startfile('cpus.csv')
        print("Button 1 clicked!")
    def button2a():
        os.startfile('amd.csv')
        print("Button 2 clicked!")
    def button3a():
        os.startfile('ram.csv')
        print("Button 3 clicked!")
    def button4a():
        os.startfile('mobos.csv')
        print("Button 4 clicked!")
    def button5a():
        os.startfile('amdmobo.csv')
        print("Button 5 clicked!")
    def button6a():
        os.startfile('psu.csv')
        print("Button 6 clicked!")
    def button7a():
        os.startfile('gpu.csv')
        print("Button 7 clicked!")
    def button8a():
        os.startfile('storage.csv')
        print("Button 8 clicked!")
    def button9a():
        os.startfile('case.csv')
        print("Button 9 clicked!")

    button1 = tk.Button(button_frame, text="Intel CPUs", font=("Arial", 18), width=18, height=2, command=button1a)
    button1.grid(row=0, column=0, padx=10, pady=10)

    button2 = tk.Button(button_frame, text="AMD CPUs", font=("Arial", 18), width=18, height=2, command=button2a)
    button2.grid(row=0, column=1, padx=10, pady=10)

    button3 = tk.Button(button_frame, text="RAM Sticks", font=("Arial", 18), width=18, height=2, command=button3a)
    button3.grid(row=0, column=2, padx=10, pady=10)

    button4 = tk.Button(button_frame, text="Intel Motherboards", font=("Arial", 18), width=18, height=2, command=button4a)
    button4.grid(row=1, column=0, padx=10, pady=10)

    button5 = tk.Button(button_frame, text="AMD Motherboards", font=("Arial", 18), width=18, height=2, command=button5a)
    button5.grid(row=1, column=1, padx=10, pady=10)

    button6 = tk.Button(button_frame, text="Power Supplies", font=("Arial", 18), width=18, height=2, command=button6a)
    button6.grid(row=1, column=2, padx=10, pady=10)

    button7 = tk.Button(button_frame, text="Graphics Cards", font=("Arial", 18), width=18, height=2, command=button7a)
    button7.grid(row=2, column=0, padx=10, pady=10)

    button8 = tk.Button(button_frame, text="Storage Devices", font=("Arial", 18), width=18, height=2, command=button8a)
    button8.grid(row=2, column=1, padx=10, pady=10)

    button9 = tk.Button(button_frame, text="PC Cases", font=("Arial", 18), width=18, height=2, command=button9a)
    button9.grid(row=2, column=2, padx=10, pady=10)

#admin window
def adminpage():
    builder11 = tk.Toplevel(root)  
    builder11.geometry('810x450')
    builder11.title("Admin Login Page")
    g=tk.Label(builder11, text='ADMIN Login', font=("Arial Black",20), justify="center")
    g.pack(pady=5)
    def check():
        mysqldb = mysql.connector.connect(host=os.getenv("DB_HOST", "localhost"), user=os.getenv("DB_USER", "root"), password=os.getenv("DB_PASSWORD"), database="adminlogin")
        mycursor=mysqldb.cursor()
        uname=userentry.get()
        password=passentry.get()
        sql='select * from login where username=%s and password=%s'
        mycursor.execute(sql,[(uname),(password)])
        results=mycursor.fetchall()
        if results:
            messagebox.showinfo("",'Login Successful')
            builder11.destroy()
            control()
            return True
        else:
            messagebox.showinfo("",'Incorrect Username and Password')
            return False

    tk.Label(builder11, text="Username:", font=("Times New Roman", 28)).place(x=10,y=80)
    userentry = tk.Entry(builder11, font=("Arial", 18), width=30)
    userentry.place(x=250,y=89)
    tk.Label(builder11, text="Password:", font=("Times New Roman", 28)).place(x=10,y=160)
    passentry = tk.Entry(builder11, font=("Arial", 18), width=30)
    passentry.place(x=250,y=169)
    tk.Button(builder11,text='Login',font=('Arial Black',18),command=check,width=10,bg='light gray').place(x=330,y=290)

#To Display all the selected Parts
def display():
    builder10 = tk.Toplevel(root)  
    builder10.geometry('810x550')
    builder10.title("PC Builder")
    g=tk.Label(builder10, text='Final PC Part Picker List', font=("Arial Black",20), justify="center")
    g.pack(pady=5)
    final=''
    for i in range(len(parts)):
        final+=f'{parts[i]}: '
        final+=finallist[i]
        final+='\n'
    finalpar=tk.Label(builder10, text=final, font=('Times New Roman',20),justify='left')
    finalpar.pack(pady=10)
    totalcost=f'Total Cost= ${total_cost}'
    finalpcos=tk.Label(builder10, text=totalcost, font=('Arial Black',20),fg="green",justify='left')
    finalpcos.pack(pady=10)

    #To confirm the selected parts
    def confirmbuild(response):
        if response == "yes":
            mailbod=dict(zip(parts,link))
            f=open('final.txt','w')
            f.write(str(mailbod))
            f.close()
            builder10.destroy()
            from subprocess import call
            def openfile():
                call(["python","Email.py"])
            openfile()
            
        elif response == "no":
            builder10.destroy() 

    button_frame = tk.Frame(builder10)
    button_frame.pack(pady=20)

    tk.Label(button_frame, text="Confirm your PC build:", font=("Times New Roman", 20)).pack(side="left", padx=10)
    tk.Button(button_frame, text="Yes", font=("Arial", 17), bg="lightgreen", command=lambda: confirmbuild("yes")).pack(side="left", padx=5)
    tk.Button(button_frame, text="No", font=("Arial", 17), bg="lightcoral", command=lambda: confirmbuild("no")).pack(side="left", padx=5)
    builder10.mainloop()

#the builder function
def builder():
    #Prefrences Window
    global total_cost
    finallist.clear()
    link.clear()
    total_cost=0
    def submit():
        global purpose, prefercpu
        purpose = gamorwork.get()
        prefercpu = intoramd.get()
        
        print(f"PC Purpose: {purpose}")
        print(f"Preferred CPU: {prefercpu}")
        
        builder1.destroy()
        cpuchoice()

    builder1 = tk.Toplevel(root)  
    builder1.geometry('650x300')
    builder1.title("PC Builder")
    g=tk.Label(builder1, text='PREFERENCES', font=("Arial Black",20), justify="center")
    g.pack(pady=5)
    tk.Label(builder1, text="1. What is the purpose of building your new PC?",font=("Times New Roman",15)).pack(padx=5,pady=10,anchor=W)
    gamorwork = tk.StringVar()  
    ttk.Radiobutton(builder1, text="Gaming", variable=gamorwork, value="Gaming").pack(padx=20,anchor=W)
    ttk.Radiobutton(builder1, text="Work", variable=gamorwork, value="Work").pack(padx=20,anchor=W)

    tk.Label(builder1, text="2. What is your preferred CPU?",font=("Times New Roman",15)).pack(padx=5,pady=10,anchor=W)
    intoramd = tk.StringVar() 
    ttk.Radiobutton(builder1, text="Intel", variable=intoramd, value="Intel").pack(padx=20,anchor=W)
    ttk.Radiobutton(builder1, text="AMD", variable=intoramd, value="AMD").pack(padx=20,anchor=W)

    submitbut = tk.Button(builder1, text=("Submit"), command=submit)
    submitbut.pack(pady=20)
    name=tk.Label(builder1, text='Made by Kishan Kumar', font=('Times New Roman',15),justify='right',anchor='e') 
    name.pack(fill='both',padx=15,pady=10)

    #Power supply choice
    def psuselect():
        global cpuintchoice,cpuamdchoice
        builder9 = tk.Toplevel(root)  
        builder9.geometry('810x480')
        builder9.title("PC Builder")
        g=tk.Label(builder9, text='Power Supply Selection', font=("Arial Black",20), justify="center")
        g.pack(pady=5)
        def submitpsu():
                global total_cost
                cpuselect=int(mobointchoice.get())
                finallist.append(lis[cpuselect-1][1])
                link.append(lis[cpuselect-1][4])
                total_cost=total_cost+int(lis[cpuselect-1][2][1:])
                print(cpuselect)
                print(finallist)
                builder9.destroy()
                display()  
        f=open('psu.csv','r')
        r=csv.reader(f)
        lis=list(r)
        intelcpu=''
        for i in lis:
            intl=i[0],i[1],'-',i[2],'\n'
            for j in intl:
                intelcpu+=f'{j}  '
        intlc=tk.Label(builder9, text=intelcpu, font=('Arial',15),justify='left',anchor=W) 
        intlc.pack(fill='both',padx=15,pady=10)

        sug1g='''Suggestion:
    It is recommended to select a PC with 600W or 
    above for longetivity and further upgrades.'''
        sug1=tk.Label(builder9, text=sug1g, font=('Times New Roman',16),justify='left')
        sug1.pack(fill='both',padx=10,pady=10)
        
        tk.Label(builder9, text="Enter Power Supply Choice Number:",font=('Times New Roman',18)).pack(pady='8')
        mobointchoice = tk.Entry(builder9, width=30)
        mobointchoice.pack(pady=10)
        
        submit_button = tk.Button(builder9, text="SUBMIT",font=('Impact',12),command=submitpsu)
        submit_button.pack(pady=10)
        builder9.mainloop()

    #Case Choice
    def caseselect():
        global cpuintchoice,cpuamdchoice
        builder8 = tk.Toplevel(root)  
        builder8.geometry('650x457')
        builder8.title("PC Builder")
        g=tk.Label(builder8, text='Case Selection', font=("Arial Black",20), justify="center")
        g.pack(pady=5)
        def submitcas():
                global total_cost
                cpuselect=int(mobointchoice.get())
                finallist.append(lis[cpuselect-1][1])
                link.append(lis[cpuselect-1][4])
                total_cost=total_cost+int(lis[cpuselect-1][2][1:])
                print(cpuselect)
                print(finallist)
                builder8.destroy()
                psuselect()
        f=open('case.csv','r')
        r=csv.reader(f)
        lis=list(r)
        intelcpu=''
        for i in lis:
            intl=i[0],i[1],'-',i[2],'\n'
            for j in intl:
                intelcpu+=f'{j}  '
        intlc=tk.Label(builder8, text=intelcpu, font=('Arial',15),justify='left',anchor=W) 
        intlc.pack(fill='both',padx=15,pady=10)

        sug1g='''Suggestion:
    Select according to your budget.'''
        sug1=tk.Label(builder8, text=sug1g, font=('Times New Roman',16),justify='left')
        sug1.pack(fill='both',padx=10,pady=10)
        
        tk.Label(builder8, text="Enter Case Choice Number:",font=('Times New Roman',18)).pack(pady='8')
        mobointchoice = tk.Entry(builder8, width=30)
        mobointchoice.pack(pady=10)
        
        submit_button = tk.Button(builder8, text="SUBMIT",font=('Impact',12),command=submitcas)
        submit_button.pack(pady=10)
        builder8.mainloop()

    #Storage Choice
    def storageselect():
        global cpuintchoice,cpuamdchoice
        builder7 = tk.Toplevel(root)  
        builder7.geometry('650x457')
        builder7.title("PC Builder")
        g=tk.Label(builder7, text='Storage Selection', font=("Arial Black",20), justify="center")
        g.pack(pady=5)
        def submitstor():
                global total_cost
                cpuselect=int(mobointchoice.get())
                finallist.append(lis[cpuselect-1][1])
                link.append(lis[cpuselect-1][4])
                total_cost=total_cost+int(lis[cpuselect-1][2][1:])
                print(cpuselect)
                print(finallist)
                builder7.destroy()
                caseselect()
        f=open('storage.csv','r')
        r=csv.reader(f)
        lis=list(r)
        intelcpu=''
        for i in lis:
            intl=i[0],i[1],'-',i[2],'\n'
            for j in intl:
                intelcpu+=f'{j}  '
        intlc=tk.Label(builder7, text=intelcpu, font=('Arial',15),justify='left',anchor=W) 
        intlc.pack(fill='both',padx=15,pady=10)

        sug1g='''Suggestion:
    Select according to your budget.'''
        sug1=tk.Label(builder7, text=sug1g, font=('Times New Roman',16),justify='left')
        sug1.pack(fill='both',padx=10,pady=10)
        
        tk.Label(builder7, text="Enter Storage Choice Number:",font=('Times New Roman',18)).pack(pady='8')
        mobointchoice = tk.Entry(builder7, width=30)
        mobointchoice.pack(pady=10)
        
        submit_button = tk.Button(builder7, text="SUBMIT",font=('Impact',12),command=submitstor)
        submit_button.pack(pady=10)
        builder7.mainloop()

    #GPU Choice
    def gpuchoice():
        global cpuintchoice,cpuamdchoice
        builder6 = tk.Toplevel(root)  
        builder6.geometry('650x457')
        builder6.title("PC Builder")
        g=tk.Label(builder6, text='GPU Selection', font=("Arial Black",20), justify="center")
        g.pack(pady=5)
        def submitgpu():
                global total_cost
                cpuselect=int(mobointchoice.get())
                finallist.append(lis[cpuselect-1][1])
                link.append(lis[cpuselect-1][4])
                total_cost=total_cost+int(lis[cpuselect-1][2][1:])
                print(cpuselect)
                print(finallist)
                builder6.destroy()
                storageselect()   
        f=open('gpu.csv','r')
        r=csv.reader(f)
        lis=list(r)
        intelcpu=''
        for i in lis:
            intl=i[0],i[1],'-',i[2],'\n'
            for j in intl:
                intelcpu+=f'{j}  '
        intlc=tk.Label(builder6, text=intelcpu, font=('Arial',15),justify='left',anchor=W) 
        intlc.pack(fill='both',padx=15,pady=10)
 
        sug1g='''Suggestion:
    Select according to your budget.'''
        sug1=tk.Label(builder6, text=sug1g, font=('Times New Roman',16),justify='left')
        sug1.pack(fill='both',padx=10,pady=10)
        
        tk.Label(builder6, text="Enter Graphics Card Choice Number:",font=('Times New Roman',18)).pack(pady='8')
        mobointchoice = tk.Entry(builder6, width=30)
        mobointchoice.pack(pady=10)
        
        submit_button = tk.Button(builder6, text="SUBMIT",font=('Impact',12),command=submitgpu)
        submit_button.pack(pady=10)
        builder6.mainloop()

    #to check if u want a Gpu or not
    def gpuchoiceselect():
        global cpuintchoice,cpuamdchoice
        builder5 = tk.Toplevel(root)  
        builder5.geometry('650x350')
        builder5.title("PC Builder")
        g=tk.Label(builder5, text='GPU Selection', font=("Arial Black",20), justify="center")
        g.pack(pady=5)
        def on_yes():
            print('continue')
            builder5.destroy()
            gpuchoice()

        def on_no():
            print('next selection')
            builder5.destroy()
            finallist.append('None')
            link.append('None')
            storageselect()
        gpuchous='''Since you have selected a CPU with 
        Integrated Graphics, it is not required to select a GPU.

        Do you still wish to continue?'''
        label = tk.Label(builder5, text=gpuchous,font=("Times New Roman",20), justify="center",anchor=E, padx=10, pady=10)
        label.pack(pady=20)

        button_frame = tk.Frame(builder5)
        button_frame.pack()

        yes_button = tk.Button(button_frame, text="Yes",font=("Impact", 15), command=on_yes, width=10)
        yes_button.pack(side="left", padx=10)

        no_button = tk.Button(button_frame, text="No",font=("Impact", 15), command=on_no, width=10)
        no_button.pack(side="left", padx=10)
        builder5.mainloop()

    #ram selection
    def ramselect():
        global cpuintchoice,cpuamdchoice
        builder4 = tk.Toplevel(root)  
        builder4.geometry('750x510')
        builder4.title("PC Builder")
        g=tk.Label(builder4, text='RAM Selection', font=("Arial Black",20), justify="center")
        g.pack(pady=5)
        def submitram():
                global total_cost
                cpuselect=int(mobointchoice.get())
                finallist.append(lis[cpuselect-1][1])
                link.append(lis[cpuselect-1][4])
                total_cost=total_cost+int(lis[cpuselect-1][2][1:])
                print(cpuselect)
                print(finallist)
                builder4.destroy()
                if ig==1:
                   gpuchoiceselect()
                else:
                    gpuchoice()
        f=open('ram.csv','r')
        r=csv.reader(f)
        lis=list(r)
        intelcpu=''
        for i in lis:
            intl=i[0],i[1],'-',i[2],'\n'
            for j in intl:
                intelcpu+=f'{j}  '
        intlc=tk.Label(builder4, text=intelcpu, font=('Arial',15),justify='left',anchor=W) 
        intlc.pack(fill='both',padx=15,pady=10)
 
        sug1g='''Suggestion:
    It is suggested that you choose a RAM kit of atleast 16GB and 3200MHz
    or higher speeds according to your budget.'''
        sug1=tk.Label(builder4, text=sug1g, font=('Times New Roman',16),justify='left', anchor=W)
        sug1.pack(pady=20)
        
        tk.Label(builder4, text="Enter RAM Choice Number:",font=('Times New Roman',18)).pack(pady='8')
        mobointchoice = tk.Entry(builder4, width=30)
        mobointchoice.pack(pady=10)
        
        submit_button = tk.Button(builder4, text="SUBMIT",font=('Impact',12),command=submitram)
        submit_button.pack(pady=10)
        builder4.mainloop()

    #motherboard selection
    def moboselect():
        global cpuintchoice,cpuamdchoice
        builder3 = tk.Toplevel(root)  
        builder3.geometry('650x480')
        builder3.title("PC Builder")
        g=tk.Label(builder3, text='Motherboard Selection', font=("Arial Black",20), justify="center")
        g.pack(pady=5)
        
        def submitmobo():
                global cpuselect,total_cost
                if prefercpu=='Intel':
                    cpuselect=int(mobointchoice.get())
                else:
                    cpuselect=int(moboamdchoice.get())

                finallist.append(lis[cpuselect-1][1])
                link.append(lis[cpuselect-1][4])
                total_cost=total_cost+int(lis[cpuselect-1][2][1:])
                print(cpuselect)
                print(finallist)

                builder3.destroy()
                ramselect()

        if prefercpu=='Intel':
            f=open('mobos.csv','r')
            r=csv.reader(f)
            lis=list(r)
            intelcpu=''
            for i in lis:
                intl=i[0],i[1],'-',i[2],'\n'
                for j in intl:
                    intelcpu+=f'{j}  '
            
            intlc=tk.Label(builder3, text=intelcpu, font=('Arial',15),justify='left',anchor=W) 
            intlc.pack(fill='both',padx=15,pady=10)
            sug1g='*These Motherboards are filtered to be compatible with your Selected CPU'
            sug1=tk.Label(builder3, text=sug1g, font=('Times New Roman',16),justify='left', anchor=W)
            sug1.pack(pady=20)
            tk.Label(builder3, text="Enter Motherboard Choice Number:",font=('Times New Roman',18)).pack(pady='8')
            mobointchoice = tk.Entry(builder3, width=30)
            mobointchoice.pack(pady=10)
            
            submit_button = tk.Button(builder3, text="SUBMIT",font=('Impact',12),command=submitmobo )
            submit_button.pack(pady=10)

        else:
            f=open('amdmobo.csv','r')
            r=csv.reader(f)
            lis=list(r)
            amdcpu=''
            for i in lis:
                amdlis=i[0],i[1],'-',i[2],'\n'
                for j in amdlis:
                    amdcpu+=f'{j}  '
            amdc=tk.Label(builder3, text=amdcpu, font=('Arial',15),justify='left',anchor=W) 
            amdc.pack(fill='both',padx=15,pady=10)
            sug1g='*These Motherboards are filtered to be compatible with your Selected CPU'
            sug1=tk.Label(builder3, text=sug1g, font=('Times New Roman',16),justify='left', anchor=W)
            sug1.pack(pady=20)
            tk.Label(builder3, text="Enter Motherboard Choice Number:",font=('Times New Roman',18)).pack(pady='8')
            moboamdchoice = tk.Entry(builder3, width=30)
            moboamdchoice.pack(pady=10)
            submit_button = tk.Button(builder3, text="SUBMIT",font=('Impact',12), command=submitmobo)
            submit_button.pack(pady=10)
        builder3.mainloop()

    #cpu selection
    def cpuchoice():
        global cpuintchoice,cpuamdchoice
        builder2 = tk.Toplevel(root)  
        builder2.geometry('650x600')
        builder2.title("PC Builder")
        g=tk.Label(builder2, text='CPU Selection', font=("Arial Black",20), justify="center")
        g.pack(pady=5)
        def submitcpu():
            global cpuselect,total_cost,ig
            if prefercpu=='Intel':
                cpuselect=int(cpuintchoice.get())
                if cpuselect<=6:
                    ig=1
                else:
                    ig=0
            else:
                cpuselect=int(cpuamdchoice.get())
                if cpuselect<=5:
                    ig=1
                else:
                    ig=0
            print('ig=',ig)
            finallist.append(lis[cpuselect-1][1])
            link.append(lis[cpuselect-1][4])
            total_cost=total_cost+int(lis[cpuselect-1][2][1:])
            print(cpuselect)
            print(finallist)

            builder2.destroy()
            moboselect()

        if prefercpu=='Intel':
            f=open('cpus.csv','r')
            r=csv.reader(f)
            lis=list(r)
            intelcpu=''
            for i in lis:
                intl=i[0],i[1],'-',i[2],'\n'
                for j in intl:
                    intelcpu+=f'{j}  '
            
            intlc=tk.Label(builder2, text=intelcpu, font=('Arial',15),justify='left',anchor=W) 
            intlc.pack(fill='both',padx=15,pady=10)
            if purpose=='Gaming':
                sug1g='''Suggestion:
    Since you are building your PC for Creative purposes, 
    a seperate GPU is recommended so it is suggested to select 
    a CPU without Intergrated Graphics [without (IG) Tag].'''
                sug1=tk.Label(builder2, text=sug1g, font=('Times New Roman',16),justify='left', anchor=W)
                sug1.pack(pady=20)
            else:
                sug1w='''Suggestion:
    Since you are building your PC for Work purposes, a
    seperate GPU is not required so it is suggested to select 
    a CPU with Intergrated Graphics [with (IG) Tag]'''
                sug11=tk.Label(builder2, text=sug1w, font=('Times New Roman',16),justify='left', anchor=W)
                sug11.pack(pady=20)
            tk.Label(builder2, text="Enter CPU Choice Number:",font=('Times New Roman',18)).pack(pady='8')
            cpuintchoice = tk.Entry(builder2, width=30)
            cpuintchoice.pack(pady=10)
            
            submit_button = tk.Button(builder2, text="SUBMIT",font=('Impact',12),command=submitcpu )
            submit_button.pack(pady=10)
 
        else:
            f=open('amd.csv','r')
            r=csv.reader(f)
            lis=list(r)
            amdcpu=''
            for i in lis:
                amdlis=i[0],i[1],'-',i[2],'\n'
                for j in amdlis:
                    amdcpu+=f'{j}  '
            amdc=tk.Label(builder2, text=amdcpu, font=('Arial',15),justify='left',anchor=W) 
            amdc.pack(fill='both',padx=15,pady=10)
            if purpose=='Gaming':
                sug1g='''Suggestion:
    Since you are building your PC for Creative purposes, 
    a seperate GPU is recommended so it is suggested to select 
    a CPU without Intergrated Graphics [without (IG) Tag].'''
                sug1=tk.Label(builder2, text=sug1g, font=('Times New Roman',16),justify='left', anchor=W)
                sug1.pack(pady=20)
            else:
                sug1w='''Suggestion:
    Since you are building your PC for Work purposes, a
    seperate GPU is not required so it is suggested to select 
    a CPU with Intergrated Graphics [with (IG) Tag]'''
                sug11=tk.Label(builder2, text=sug1w, font=('Times New Roman',16),justify='left', anchor=W)
                sug11.pack(pady=20)
            tk.Label(builder2, text="Enter CPU Choice Number:",font=('Times New Roman',18)).pack(pady='8')
            cpuamdchoice = tk.Entry(builder2, width=30)
            cpuamdchoice.pack(pady=10)
            submit_button = tk.Button(builder2, text="SUBMIT",font=('Impact',12), command=submitcpu)
            submit_button.pack(pady=10)
        builder2.mainloop()
    builder1.mainloop()

#main window
welcome='''Welcome to PC Part Picker!
Easily build your dream PC with our selection, compatibility 
checks, and up-to-date pricing. Start your build today!'''

welcomlab=tk.Label(root, text=welcome, font=('Times New Roman',30),justify='center')
welcomlab.pack(pady=50)

button_frame = tk.Frame(root)
button_frame.pack(pady=20)


# Create and pack three buttons side by side
button1 = tk.Button(button_frame, text="About", font=("Impact", 25),foreground='black',background='light gray',width= 12,command=info)
button1.pack(side=tk.LEFT, padx=30)

button2 = tk.Button(button_frame, text="Builder", font=("Impact", 25),foreground='black',background='light gray',width= 12,command=builder)
button2.pack(side=tk.LEFT, padx=30)

button3 = tk.Button(button_frame, text="Guide", font=("Impact", 25),foreground='black',background='light gray',width= 12,command=guide)
button3.pack(side=tk.LEFT, padx=30)

button4 = tk.Button(button_frame, text="Admin", font=("Impact", 25),foreground='black',background='light gray',width= 12, command=adminpage)
button4.pack(side=tk.LEFT, padx=30)

name=tk.Label(root, text='Made by Kishan Kumar', font=('Times New Roman',15),justify='right',anchor='e')
name.pack(fill='both',padx=15,pady=25)


# Run the application
root.mainloop()