from assets.database import conn,cursor

def total_sales():
    cursor.execute('select sum(total_amount) from sales')
    print('Total sales:',cursor.fetchone()[0])

def available_cars():
    cursor.execute('select * from cars where stock>0')
    for row in cursor.fetchall():
        print(row)

def report_management_panel():
    while True:
        print('''
        REPORT MANAGEMENT PANEL
        1>View Total sales
        2>View Available cars
        3>Back
    ''')
        c = int(input('Enter choice: '))

        if c == 1:
            total_sales()
        elif c == 2:
            available_cars()
        elif c == 3:
            break
        else:
            print('invalid choice')