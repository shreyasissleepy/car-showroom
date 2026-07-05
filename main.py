from assets.customer import customer_management_panel
from assets.cars import car_management_panel
from assets.sales import sales_management_panel
from assets.report import report_management_panel
import assets.database

while True:
    print('''
=====DREAM CAR SHOWROOM====
1>CUSTOMER MANAGEMENT PANEL
2>CAR MANAGEMENT PANEL
3>SALES MANAGEMENT PANEL
4>REPORT MANAGEMENT PANEL
5>EXIT
''')
    c = int(input('> '))

    if c==1:
        customer_management_panel()
    elif c==2:
        car_management_panel()
    elif c==3:
        sales_management_panel()
    elif c==4:
        report_management_panel()
    else:
        break