from pickle import *

class customer():
    fname = ""
    sname = ""
    postCode = ""

class order():
    orderID = -1
    date_of_order = 'NA'


def load_data():
    global lst_customer, lst_order
    try:
        fh = open("library.data", "rb")
        lst_customer = load(fh)
        lst_order = load(fh)
        fh.close()
    except:
        lst_customer = []
        lst_order = []

def save_data():
    fh = open("library.data", "wb")
    dump(lst_customer, fh)
    dump(lst_order, fh)
    fh.close()