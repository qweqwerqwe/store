from openpyxl import load_workbook
import sys
import psycopg


def get_connection():
    return psycopg.connect(
        host='localhost', 
        port='5433', 
        dbname='store_db', 
        user='postgres', 
        password='atdhfkm27z'
    )


def parse_items():
    connection = get_connection()
    cursor = connection.cursor()


    wb = load_workbook('import/Tovar.xlsx')
    sheet = wb.active

    rows = sheet.iter_rows(values_only=True, min_row=2, max_row=31)
    next(rows)
    
    cursor.executemany("""
        INSERT INTO public.app_item (article, name, unit, price, supplier,
                        manufacturer, category, dismount, amount, discription, picture)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
""", rows)
    
    connection.commit()


def parse_pick():
    connection = get_connection()
    cursor = connection.cursor()


    wb = load_workbook('import/Пункты выдачи_import.xlsx')
    sheet = wb.active

    rows = sheet.iter_rows(values_only=True, min_row=2, max_row=36)
    next(rows)
    
    cursor.executemany("""
        INSERT INTO public.app_pickuppoint (address)
        VALUES (%s)
""", rows)
    
    connection.commit()


def parse_orders():
    connection = get_connection()
    cursor = connection.cursor()


    wb = load_workbook('import/Заказ_import.xlsx')
    sheet = wb.active

    rows = sheet.iter_rows(values_only=True, min_row=2, max_row=11)
    next(rows)
    
    cursor.executemany("""
        INSERT INTO public.app_pickuppoint (address)
        VALUES (%s)
""", rows)
    
    connection.commit()


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    parse_orders()