from assets.database import conn,cursor

def add_customer(): #add a customer to customers database #Error handling
    name = input('Enter customer name: ')
    phone = input('Enter customer phone no.: ')
    email = input('Enter customer email: ')
    address = input('Enter customer address: ')

    query = f'''insert into customers (name,phone,email,address)
    values ('{name}','{phone}','{email}','{address}')
    '''

    cursor.execute(query)
    print('Customer added successfully')
    conn.commit()

def view_customers(): #select all customers in database
    cursor.execute('select * from customers')

    print('C_id\tName\t\tPhone\t\tEmail\t\tAddress')
    for c in cursor.fetchall():
        print(f'{c[0]}\t{c[1]}\t{c[2]}\t{c[3]}\t{c[4]}')

def remove_customer(): #Function for removing a customer
    try:# Error handling
        print('Enter details of customer to be removed......')
        command = input('format {attribute}={value}> ')
        sep = command.strip().split('=') #seperate both entries
        cursor.execute(f'delete from customers where {sep[0]}={sep[1]}')
        conn.commit()
        print('Customer removed successfully')
    except:
        print('invalid customer')



def customer_management_panel():
    while True:
        print('''
        CUSTOMER MANAGEMENT PANEL
        1>Add customer
        2>View customers
        3>Remove customers
        4>Back
    ''')
        c = int(input('Enter choice: '))

        if c == 1:
            add_customer()
        elif c == 2:
            view_customers()
        elif c == 3:
            remove_customer()
        elif c==4:
            break
        else:
            print('invalid choice')