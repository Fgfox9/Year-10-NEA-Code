from tkinter import *
from tkinter import messagebox
from datastructures import *
from PIL import ImageTk, Image
import pickle
import datetime
import random

orderContent = []
usernames = []

sweets_dict = {
    "Caramel Twist",
    "Orange Crush",
    "Chocolate Bar",
    "Brazil Nut in Chocolate",
    "Cornish Fudge"
    "Strawberry Treat",
    "Orange Smoothie",
    "Toffee Bar",
    "Hazelnut Triangle",
    "Coconut Dream"
}

# loading the user_info file so that data can be accessed
try:
    fh = open("user_info.data", "rb")
    users = load(fh)
    fh.close()
except FileExistsError:
    users = {}

def view_items():
    global my_label
    global button_forward
    global button_back
    global status

    menu = Toplevel()
    menu.title("Current Items")

    # open the image
    sweet1 = ImageTk.PhotoImage(Image.open("U:\My Pictures\Caramel Twist.png"))
    sweet2 = ImageTk.PhotoImage(Image.open("U:\My Pictures\Orange Crush.png"))
    sweet3 = ImageTk.PhotoImage(Image.open("U:\My Pictures\Chocolate Bar.png"))
    sweet4 = ImageTk.PhotoImage(Image.open("U:\My Pictures\cangle.png"))
    sweet5 = ImageTk.PhotoImage(Image.open("U:\My Pictures\cornish fudge.png"))
    sweet6 = ImageTk.PhotoImage(Image.open("U:\My Pictures\strawberry treat.png"))
    sweet7 = ImageTk.PhotoImage(Image.open("U:\My Pictures\orange smoothie.png"))
    sweet8 = ImageTk.PhotoImage(Image.open("U:\My Pictures\orange smoothie.png"))
    sweet9 = ImageTk.PhotoImage(Image.open("U:\My Pictures\cornish fudge.png"))
    sweet10 = ImageTk.PhotoImage(Image.open("U:\My Pictures\cangle.png"))

    image_lst = [sweet1, sweet2, sweet3, sweet4, sweet5, sweet6, sweet7, sweet8, sweet9, sweet10]

    my_label = Label(menu, image=sweet1)
    my_label.grid(row=0, column=0, columnspan=3)

    # showing what image number this is in the list of images
    status = Label(menu, text="Item 1 of " + str(len(image_lst)), bd=1, relief=SUNKEN, anchor=E)
    status.grid(row=2, column=0, columnspan=3, sticky=W+E)

    def forward(image_number):
        global my_label
        global button_forward
        global button_back
        global status

        my_label.grid_forget()
        status.grid_forget()
        # creating the labels so that the user can move backwards and forwards through images
        my_label = Label(menu, image=image_lst[image_number-1])
        button_forward = Button(menu, text=">>", command=lambda: forward(image_number+1))
        button_back = Button(menu, text="<<", command=lambda: back(image_number-1))


        # if the image is the last image the forward button will be disabled
        if image_number == 9:
            button_forward = Button(menu, text=">>", state=DISABLED)
        my_label.grid(row=0, column=0, columnspan=3)
        button_back.grid(row=1, column=0)
        button_forward.grid(row=1, column=2)

        status = Label(menu, text="Item " + str(image_number) + " of " + str(len(image_lst)), bd=1, relief=SUNKEN, anchor=E)
        status.grid(row=2, column=0, columnspan=3, sticky=W + E)

    def back(image_number):
        global my_label
        global button_forward
        global button_back
        global status

        my_label.grid_forget()
        status.grid_forget()
        # creating the labels so that the user can move backwards and forwards through images
        my_label = Label(menu, image=image_lst[image_number - 1])
        button_forward = Button(menu, text=">>", command=lambda: forward(image_number + 1))
        button_back = Button(menu, text="<<", command=lambda: back(image_number - 1))


        # if the image is the first image, the back button will be disabled
        if image_number == 1:
            button_back = Button(menu, text="<<", state=DISABLED)

        my_label.grid(row=0, column=0, columnspan=3)
        button_back.grid(row=1, column=0)
        button_forward.grid(row=1, column=2)

        status = Label(menu, text="Item " + str(image_number) + " of " + str(len(image_lst)), bd=1, relief=SUNKEN, anchor=E)
        status.grid(row=2, column=0, columnspan=3, sticky=W + E)

    button_back = Button(menu, text="<<", command=back, state=DISABLED)
    button_forward = Button(menu, text=">>", command=lambda: forward(2))
    button_quit = Button(menu, text="Exit", command=menu.destroy)

    button_back.grid(row=1, column=0)
    button_forward.grid(row=1, column=2)
    button_quit.grid(row=1, column=1)


def user_sign_up():
    global username_entry
    global password_entry

    # creating the window for making a new account
    sign_up = Tk()
    sign_up.title("Create a New Account")

    username_label = Label(sign_up, text=f"Username")
    username_label.pack()

    username_entry = Entry(sign_up)
    username_entry.pack()

    password_label = Label(sign_up, text=f"Password")
    password_label.pack()

    password_entry = Entry(sign_up, show="*")
    password_entry.pack()

    # creating a sign-up button with the command to save this information
    confirm_details = Button(sign_up, text="Sign Up", command=save_info)
    confirm_details.pack()

# Creating a window for users to log in to
def user_log_in():
    global result_label
    global username_entry2
    global password_entry2
    global log_in

    log_in = Tk()
    log_in.title("Log in to an Existing Account")

    username_label = Label(log_in, text=f"Username")
    username_label.pack()

    username_entry2 = Entry(log_in)
    username_entry2.pack()

    password_label = Label(log_in, text=f"Password")
    password_label.pack()

    password_entry2 = Entry(log_in, show="*")
    password_entry2.pack()

    # creating a button so that when a user logs in it checks if this users details are correct
    confirm_details = Button(log_in, text="Log in", command=fetch_data)
    confirm_details.pack()

    result_label = Label(log_in, text='')
    result_label.pack()


# Saving the information of the newly made account
def save_info():
    global username
    global password

    username = username_entry.get()
    password = password_entry.get()

    if username == "":
        messagebox.showinfo("Error", "Please input a username")
    if password == "":
        messagebox.showinfo("Error", "Please input a password")
    else:
        users[username] = password

        with open("user_info.data", "wb") as f:
            pickle.dump(users, f)
            f.close()

        messagebox.showinfo("Success", "Your account has been created!")
        username_entry.delete(0, "end")
        password_entry.delete(0, "end")


def view_orders():
    global orders
    username2 = username_entry2.get()
    orders = Tk()
    orders.title(f"{username2}'s Orders")
    orders.geometry('350x300')
    orders_label = Label(orders, text="These are all your orders!")
    orders_label.pack()
    order_num = Listbox(orders, width=55, height=15)
    order_num.pack()

    with open(f"{username2}.txt", 'r') as userOrder:
        contents = userOrder.read()

    rows = contents.split('\n')
    selected_rows = []

    for row in rows:
        if "order_number" in row.lower():
            selected_rows.append(row)

    for row in selected_rows:
        fields = row.split(',')
        order_num.insert(END, f"{fields[0]}, {fields[2]}, {fields[3]}")

    exit_orders = Button(orders, text="Back", command=menu2.deiconify)
    exit_orders.pack()


def payment():
    global name_entry
    global scname_entry
    global address_entry
    global email_entry
    global postcode_entry
    global payments

    checkout_window.destroy()

    payments = Tk()
    payments.title("Payment")

    payments_label = Label(payments, text="Please input the following information below")
    payments_label.grid(row=0, column=0, columnspan=2)

    name_label = Label(payments, text="Please enter your first name")
    name_label.grid(row=1, column=0)
    name_entry = Entry(payments)
    name_entry.grid(row=1, column=1)

    scname_label = Label(payments, text="Please enter your second name")
    scname_label.grid(row=2, column=0)
    scname_entry = Entry(payments)
    scname_entry.grid(row=2, column=1)

    address_label = Label(payments, text="Please enter your address")
    address_label.grid(row=3, column=0)
    address_entry = Entry(payments)
    address_entry.grid(row=3, column=1)

    postcode_label = Label(payments, text="Please enter your postcode")
    postcode_label.grid(row=4, column=0)
    postcode_entry = Entry(payments)
    postcode_entry.grid(row=4, column=1)

    email_label = Label(payments, text="Please enter your email")
    email_label.grid(row=5, column=0)
    email_entry = Entry(payments)
    email_entry.grid(row=5, column=1)

    complete_button = Button(payments, text="Complete", bg='#90EE90', command=complete)
    complete_button.grid(row=6, column=0, columnspan=2)



def complete():
    fname = str(name_entry.get())
    sname = str(scname_entry.get())
    add = str(address_entry.get())
    email = str(email_entry.get())
    postcode = str(postcode_entry.get())

    if len(fname) == 0:
        messagebox.showinfo("Error", "Please input a first name")
    if len(sname) == 0:
        messagebox.showinfo("Error", "Please input a second name")
    if len(add) == 0:
        messagebox.showinfo("Error", "Please input an address")
    if len(email) == 0:
        messagebox.showinfo("Error", "Please input an email")
    if len(postcode) == 0:
        messagebox.showinfo("Error", "Please input a postcode")
    if "@" not in email:
        messagebox.showinfo("Error", "Invalid email")
        email.delete(0, END)
    else:
        invoice = Toplevel()
        invoice.title("Invoice")

        invoice_label = Label(invoice, text="Here is the receipt for your purchase")
        invoice_label.pack()

        x = str(order_details)
        y = x.split(",")
        z = y[2].replace(" item/s: ", "")
        w2 = z.split("-")

        a = y[3].replace(" grams: ", "")
        g = a.split("-")

        x = ""
        for i in g:
            x.join(i)
        print(x)

        invoice_number = order_id
        items2 = w2
        total_amount = 14.98

        invoice2 = f"Invoice Number: {invoice_number}\n"
        invoice2 += f"Customer: {fname} {sname}\n\n"
        invoice2 += f"Email: {email}\n"
        invoice2 += f"Item\tQuantity\n"
        invoice2 += f"-------------------------------------------\n"
        invoice2 += f"{items2} - {g}\n"
        invoice2 += f"Total amount: 1000g\n"
        invoice2 += f"Delivery: £4.99\n"
        invoice2 += f"Tin of sweets: £9.99"
        invoice2 += f"\n"
        invoice2 += f"Total Amount: £{total_amount}"

        inv = Text(invoice, width=50, height=15)
        inv.pack()
        inv.insert(END, invoice2)

        thanks_label = Label(invoice, text="Thank you for shopping with us, please come again soon!")
        thanks_label.pack()




def fetch_data():
    global order_details
    global w
    global menu2
    username = username_entry2.get()
    password = password_entry2.get()

    with open("user_info.data", "rb") as f:
        user = pickle.load(f)

    if len(username_entry2.get()) == 0:
        result_label.config(text="Please provide a Username!")

    if len(password_entry2.get()) == 0:
        result_label.config(text="Please provide a Password!")

    if username in user and user[username] == password:

        def create_order():
            menu2.destroy()
            order_window = Toplevel()
            order_window.title("Create an Order")

            sweet_label = Label(order_window, text="Select Sweet 1")
            sweet_label.grid(row=0, column=1)

            sweets = StringVar(order_window)
            sweets.set("Caramel Twist")
            sweets_dropdown = OptionMenu(order_window, sweets, *sweets_dict)
            sweets_dropdown.grid(row=1, column=1)

            quantity_label = Label(order_window, text="Enter the amount of sweets in grams")
            quantity_label.grid(row=2, column=1)

            quantity_entry = Entry(order_window)
            quantity_entry.grid(row=3, column=1)

            sweet2_label = Label(order_window, text="Select Sweet 2")
            sweet2_label.grid(row=4, column=1)

            sweets2 = StringVar(order_window)
            sweets2.set("Orange Crush")
            sweets2_dropdown = OptionMenu(order_window, sweets2, *sweets_dict)
            sweets2_dropdown.grid(row=5, column=1)

            quantity_label2 = Label(order_window, text="Enter the amount of sweets in grams")
            quantity_label2.grid(row=6, column=1)

            quantity_entry2 = Entry(order_window)
            quantity_entry2.grid(row=7, column=1)

            sweet2_label = Label(order_window, text="Select Sweet 3")
            sweet2_label.grid(row=8, column=1)

            sweets3 = StringVar(order_window)
            sweets3.set("Chocolate Bar")
            sweets3_dropdown = OptionMenu(order_window, sweets3, *sweets_dict)
            sweets3_dropdown.grid(row=9, column=1)

            quantity_label3 = Label(order_window, text="Enter the amount of sweets in grams")
            quantity_label3.grid(row=10, column=1)

            quantity_entry3 = Entry(order_window)
            quantity_entry3.grid(row=11, column=1)

            # choice_more = Button(order_window, text="Choose More Sweets", command=choose_more)
            # choice_more.grid(row=4, column=1)

            def checkout():
                global checkout_window
                order_window.destroy()
                with open(f"{username}.txt", 'r') as userCheckout:
                    contents = userCheckout.read()

                rows = contents.split('\n')
                selected_rows = []

                for row in rows:
                    if "order_number" in row.lower():
                        selected_rows.append(row)

                for row in selected_rows:
                    fields = row.split(',')
                    if str(order_id) in fields[0]:
                        checkout_window = Toplevel()
                        checkout_window.title(f"Checkout : {order_id}")

                        checkout_label = Label(checkout_window, text="This is your recent order")
                        checkout_label.pack()

                        checkout_order = Listbox(checkout_window, width=44, height=1)
                        checkout_order.pack()
                        x = str(order_details)
                        y = x.split(",")
                        z = y[2].replace(" item/s: ", "")
                        w = z.split("-")
                        checkout_order.insert(END, f"{w}")
                        orderContent.insert(0, w)

                        checkout_button = Button(checkout_window, text="Continue to payment", bg='#90EE90', command=payment)
                        checkout_button.pack()

            def save_order():
                global order_id
                global order_details
                global order_window
                orders1 = sweets.get()
                orders2 = sweets2.get()
                orders3 = sweets3.get()

                amount = int(quantity_entry.get())
                amount2 = int(quantity_entry2.get())
                amount3 = int(quantity_entry3.get())

                amounts = amount + amount2 + amount3

                if len(quantity_entry.get()) and len(quantity_entry2.get()) and len(quantity_entry3.get()) == 0:
                    messagebox.showinfo("Error", "Please input the amount you would like")
                if len(quantity_entry.get()) == 0:
                    messagebox.showinfo("Error", "Please input the amount you would like")
                if len(quantity_entry2.get()) == 0:
                    messagebox.showinfo("Error", "Please input the amount you would like")
                if len(quantity_entry3.get()) == 0:
                    messagebox.showinfo("Error", "Please input the amount you would like")
                else:
                    if amounts >= 1000:
                        if amounts <= 1000:
                            if int(quantity_entry.get()) <= 500:
                                if int(quantity_entry2.get()) <= 500:
                                    if int(quantity_entry3.get()) <= 500:
                                        current_time = datetime.datetime.now()
                                        # current_time.strftime(%Y/%m/%d)
                                        order_id = random.randint(1e6, 1e7 - 1)
                                        order_details = (f"order_number: {order_id}, username: {username}, item/s: {orders1} - {orders2} - {orders3}, grams: {amount} - {amount2} - {amount3}, total_grams:, {amounts}, time_ordered: {current_time}")

                                        with open(f"{username}.txt", "a") as f:
                                            f.write(f"order_number: {order_id}, username: {username}, item/s: {orders1} - {orders2} - {orders3}, grams: {amount} - {amount2} - {amount3}, total_grams:, {amounts}, time_ordered: {current_time}\n")
                                            usernames.insert(0, username)
                                        quantity_entry.delete(0, END)
                                        messagebox.showinfo("Order Saved", "Your order information has been saved!")
                                    else:
                                        messagebox.showinfo("Error", "You cannot choose more than 500 grams of 1 item")
                                    quantity_entry3.delete(0, END)
                                else:
                                    messagebox.showinfo("Error", "You cannot choose more than 500 grams of 1 item")
                                quantity_entry2.delete(0, END)
                            else:
                                messagebox.showinfo("Error", "You cannot choose more than 500 grams of 1 item")
                            quantity_entry.delete(0, END)
                        else:
                            messagebox.showinfo("Error", "Your total grams cannot be greater than 1000!")
                        quantity_entry.delete(0, END)
                        quantity_entry2.delete(0, END)
                    else:
                        messagebox.showinfo("Error", "Your total grams cannot be less than 1000!")
                    quantity_entry.delete(0, END)
                    quantity_entry2.delete(0, END)
                    quantity_entry3.delete(0, END)



            save = Button(order_window, text="Save Order", bg='#90EE90', command=save_order)
            save.grid(row=12, column=1)
            checkouts = Button(order_window, text="Checkout Order", bg='#90EE90', command=checkout)
            checkouts.grid(row=13, column=1)
        log_in.withdraw()

        menu2 = Tk()
        menu2.title(f"{username} Menu")
        menu2.geometry("100x100")

        view_label = Label(menu2, text="View Your Orders")
        view_label.pack()
        view_order = Button(menu2, text="View Orders", command=view_orders)
        view_order.pack()

        create_label = Label(menu2, text="Create an Order")
        create_label.pack()
        create_order = Button(menu2, text="Create Order", command=create_order)
        create_order.pack()

    else:
        result_label.config(text="Incorrect Details Provided")
        username_entry2.delete(0, "end")
        password_entry2.delete(0, "end")