from tkinter import *
from PIL import Image, ImageTk
import webbrowser
from tkinter.filedialog import * 
from tkinter import messagebox

recapies = {}


#fonctions
def cookie_link():
    webbrowser.open("https://butternutbakeryblog.com/brown-butter-chocolate-chip-cookie-bars/")

def cakepop_link():
    webbrowser.open("https://sallysbakingaddiction.com/homemade-cake-pops/")


def web():

    web_window = Tk()
    web_window.title("links to recipes")
    web_window.configure(background = "#F4F4D2")
    web_window.geometry("780x350")
    #default
    cookiebars = Label(web_window, text = "Cookiebars:", fg = "#00008B", bg = "#F4F4D2", font = ("times", 20)).grid(row = 1, column = 1, pady = 15)
    cakepops = Label(web_window, text = "Cakepops:", fg = "#00008B", bg = "#F4F4D2", font = ("times", 20)).grid(row = 2, column = 1, pady = 15)
    web_cookie = Button(web_window,command = cookie_link, text = "https://butternutbakeryblog.com/brown-butter-chocolate-chip-cookie-bars/", fg = "#00008B", font = ("times", 20))
    web_cakepop = Button(web_window,command = cakepop_link, text = "https://sallysbakingaddiction.com/homemade-cake-pops/", fg = "#00008B", font = ("times", 20))
    web_cookie.grid(row = 1, column = 2)
    web_cakepop.grid(row = 2, column = 2)

    row = 3
    for name, url in recapies.items():
        Label(web_window, text=f"{name}:", fg = "#00008B", bg = "#F4F4D2", font = ("times", 20)).grid(row = row, column = 1, pady = 15)
        def open_link(): 
            webbrowser.open(url)
        Button(web_window, command=open_link, text = url, fg = "#00008B", font = ("times", 20), wraplength = 500).grid(row = row, column = 2)
        row += 1

    web_window.mainloop()
    

def saveto_dictionairy():
    global recapies, name_entry, url_entry
    recapies[name_entry.get()] = url_entry.get()
    if recapies[name_entry.get()] == url_entry.get():
        messagebox.showinfo("Sucsess", "Recapi added sucessfully")
        print(recapies)


def add():
    global name_entry, url_entry
    add_window = Tk()
    add_window.title("Add a new recapi")
    add_window.geometry("500x100")
    add_window.configure(background = "#F4F4D2")

    label1 = Label(add_window, text = "Name of reacpi: ", fg = "#00008B", bg = "#F4F4D2", font = ("times", 20)).grid(row = 1, column = 1, pady = 15, padx = 15)
    label2 =  Label(add_window, text = "URL of recapi: ", fg = "#00008B", bg = "#F4F4D2", font = ("times", 20)).grid(row = 2, column = 1)

    name_entry = Entry(add_window, width = 20)
    url_entry = Entry(add_window, width = 20)
    name_entry.grid(row = 1, column = 2)
    url_entry.grid(row = 2, column = 2)

    save_button = Button(add_window, text = "Save", font = ("times", 20), height = 1, command = saveto_dictionairy)
    save_button.grid(row = 1, column = 3, rowspan = 2, padx = 15)

    add_window.mainloop()


def save_tkt():
    global recapies

    save_file = asksaveasfile(defaultextension=".txt", filetypes=[("...", "*.txt")])
    if save_file:
        for name, url in recapies.items():
            save_file.write(f"{name}: {url}\n")
        save_file.close()
        messagebox.showinfo("Success", "Recipes have been saved")
    else:
        messagebox.showwarning("Warning", "Try again, info not saved")


def cookiebars():
    #window info
    cookiewindow = Tk()
    cookiewindow.title("Cookie bars")
    cookiewindow.configure(background = "#F4F4D2")
    cookiewindow.geometry("465x500")
    #labels
    title = Label(cookiewindow, text = "Cookie Bars:", fg = "#00008B", bg = "#F4F4D2", font = ("times", 30, UNDERLINE)).grid(row = 1, column = 1)
    ingrediants = Label(cookiewindow, text = "Ingrediants: ", fg = "#00008B", bg = "#F4F4D2", font = ("times", 20)).grid(row = 2, column = 1, pady = 15)
    steps =  Label(cookiewindow, text = "Steps: ", fg = "#00008B", bg = "#F4F4D2", font = ("times", 20)).grid(row = 4, column = 1, padx = 30, pady = 15)

    ingrediants_list = Label(cookiewindow, text = "110g browned butter\n50g sugar\n100g brown sugar\n1 large egg\n\n165g flour\n1/2 tsp baking powder\n1.5 tsp vanilla extract\npinch of seasalt\n\n185g chocolate chips", font = ("times", 15), fg = "#00008B", bg = "#F4F4D2").grid(row = 3, column = 1)
    steps_list = Label(cookiewindow,text = "1. Preheat oven to 180•C\n\n2. Mix the butter once cooled with the sugar then add the egg and vanilla \n\n 3. Mix the dry ingrediants togther then add to the wet ingrdiants\n\n4. Place the batter on a square casarole and bake for 25-30 minutes", font = ("times", 15), fg = "#00008B", bg = "#F4F4D2").grid(row = 5, column = 1)

    cookiewindow.mainloop()

def cakepops():
    #window info
    cakepopwindow = Tk()
    cakepopwindow.title("Cakepops")
    cakepopwindow.configure(background = "#F4F4D2")
    cakepopwindow.geometry("475x530")
    #labels
    title = Label(cakepopwindow, text = "Cake pops:", fg = "#00008B", bg = "#F4F4D2", font = ("times", 30, UNDERLINE)).grid(row = 1, column = 1)
    ingrediants = Label(cakepopwindow, text = "Ingrediants: ", fg = "#00008B", bg = "#F4F4D2", font = ("times", 20)).grid(row = 2, column = 1, pady = 15)
    steps =  Label(cakepopwindow, text = "Steps: ", fg = "#00008B", bg = "#F4F4D2", font = ("times", 20)).grid(row = 4, column = 1, padx = 30, pady = 15)

    ingrediants_list = Label(cakepopwindow, text = "113g sofend butter\n200g sugar\n1 large egg\n240ml milk\n210g flour\n0.5 tsp baking powder\n0.25 tsp baking soda\n2 tsp vanilla extract\n0.5 tsp salt\n\n100g butter\n200g powdered sugar\n2-3 tsp milk/heavycream\n\n650g candymelt/chcolate", font = ("times", 15), fg = "#00008B", bg = "#F4F4D2").grid(row = 3, column = 1)
    steps_list = Label(cakepopwindow,text = "1.Preheat oven to 180c•\n2.Make the vanilla cake by adding the dry ingrediant to the wet ingrediants\n3.Bake for 30-35 minutes\n4.Make the forsing by mixing the butter then sugar and milk\n5.Add the cake to the forsting and mix using a mixer\n6.Roll into balls and rerigerate before dipping inot melted coating", font = ("times", 15), fg = "#00008B", bg = "#F4F4D2").grid(row = 5, column = 1)

    cakepopwindow.mainloop()

#opening screen
#creating window
window = Tk()
window.configure(background = "#F4F4D2")
window.title("Favrioute recipes")
window.geometry("600x350")
#opening screen 
title = Label(window, text = "Favrioute recipes",fg = "#00008B", bg = "#F4F4D2", font = ("times", 40, UNDERLINE)).grid(row = 1, column = 1, columnspan = 2, padx = 160)
sugested = Label(window, text = "Sugested Recapies: ",fg = "#00008B", bg = "#F4F4D2", font = ("times", 20, UNDERLINE)).grid(row = 2, column = 1, columnspan = 2)
cookie_label = Label(window, text = "Cookie Bars:", fg = "#00008B", bg = "#F4F4D2", font = ("times", 20)).grid(row = 3, column = 1)
cakepop_label = Label(window, text = "Cake Pops:", fg = "#00008B", bg = "#F4F4D2", font = ("times", 20)).grid(row = 3, column = 2)
web_button = Button(window, text = "Links", fg = "#00008B",width = 5, command = web, font = ("times", 15)).place(x = 0, y = 0)
add_button = Button(window, text = "Add", fg = "#00008B",width = 5, font = ("times", 15), command = add).place(x = 0, y = 30)
save_button = Button(window, text = "Save", fg = "#00008B",width = 5, font = ("times", 15), command = save_tkt).place(x = 0, y = 60)
#loading images
cookie_img_pil = Image.open("cookiebars.jpg")
cookie_image = ImageTk.PhotoImage(cookie_img_pil)
cakepop_img_pil = Image.open("cakepops.jpg")
cakepop_image = ImageTk.PhotoImage(cakepop_img_pil)
#displaying images
cookie_image_display = Button(window, image = cookie_image, command = cookiebars)
cakepop_image_display = Button(window, image = cakepop_image, command = cakepops)
cookie_image_display.grid(row = 4, column = 1)
cakepop_image_display.grid(row = 4, column = 2)
#mainloop
window.mainloop()