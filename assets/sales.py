from assets.database import conn,cursor

def add_sales():
    customer_id = int(input('Enter Customer_id:'))
    car_id = int(input('Enter Car_id:'))
    emp_id = int(input('Enter Emp_id:'))
    quantity = int(input('Enter quantity: '))

    cursor.execute(f'select price,stock from cars where car_id={car_id}')
    price,stock = cursor.fetchone()

    if quantity < stock:
        total_amount = price * quantity
        print(total_amount)
        cursor.execute(f'''insert into sales (customer_id,car_id,emp_id,quantity,total_amount)
                    values ({customer_id},{car_id},{emp_id},{quantity},{total_amount}) 
                    ''')
        print('Sales successfully registered....')
        cursor.execute(f'update cars set stock=stock-{quantity} where car_id={car_id}')
        conn.commit()
    else:
        print('We are low on stock')
        print(f'Current stock: {stock}')

def remove_sale():
    sale_id = int(input('Enter sale_id: '))
    cursor.execute(f'delete from sales where sale_id={sale_id}')
    print('Sale removed')
    conn.commit()

def view_sales():
    cursor.execute('select * from sales')

    print('sale_id\tcustomer_id\tcar_id\temp_id\tsale_date\tquantity\ttotal amount')
    for c in cursor.fetchall():
        print(f'{c[0]}\t{c[1]}\t\t{c[2]}\t{c[3]}\t{c[4]}\t{c[5]}\t\t{c[6]}')

def update_stock():
    car_id = int(input('Enter car_id: '))
    quantity = int(input('Enter quantity purchased:'))
    cursor.execute(f'update cars set stock=stock+{quantity} where car_id={car_id}')
    conn.commit()


def sales_management_panel():
    while True:
        print('''
        SALES MANAGEMENT PANEL
        1>Add Sale
        2>View Sales
        3>Delete Sales
        4>Update Stock
        5>Back
    ''')
        c = int(input('Enter choice: '))

        if c == 1:
            add_sales()
        elif c == 2:
            view_sales()
        elif c == 3:
            remove_sale()
        elif c==4:
            update_stock()
        elif c==5:
            break
        else:
            print('invalid choice')