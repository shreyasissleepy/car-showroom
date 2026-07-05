from assets.database import conn,cursor

def add_car(): #add a car to cars database
    brand = input('Enter car brand: ')
    model = input('Enter car model: ')
    year = input('Enter year: ')
    color = input('Enter car color: ')
    price = input('Enter price: ')
    stock = input('Enter car stock: ')

    query = f'''insert into cars (brand,model,year,color,price,stock)
    values ('{brand}','{model}','{year}','{color}','{price}','{stock}')
    '''

    cursor.execute(query)
    print('Car added successfully')
    conn.commit()

def view_cars(): #select all cars in database
    cursor.execute('select * from cars')

    print('C_id\tBrand\tModel\tYear\tColour\tPrice\tStock')
    for c in cursor.fetchall():
        print(f'{c[0]}\t{c[1]}\t{c[2]}\t{c[3]}\t{c[4]}\t{c[5]}\t{c[6]}')

def remove_car(): #Function for removing a car
    try:# Error handling
        print('Enter details of car to be removed......')
        command = int(input('car_id> '))
        cursor.execute(f'delete from cars where car_id={command}')
        conn.commit()
        print('Car removed successfully')
    except:
        print('invalid car_id')


def car_management_panel():
    while True:
        print('''
        CAR MANAGEMENT PANEL
        1>Add Car
        2>View Cars
        3>Remove Car
        4>Back
    ''')
        c = int(input('Enter choice: '))

        if c == 1:
            add_car()
        elif c == 2:
            view_cars()
        elif c == 3:
            remove_car()
        elif c==4:
            break
        else:
            print('invalid choice')