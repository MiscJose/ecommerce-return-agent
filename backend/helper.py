import os
import psycopg2

from datetime import datetime, timedelta

def check_window(order_date, vip_status):
    latest_return_date = None
    if vip_status:
        latest_return_date = order_date + timedelta(days=60)
    else:
        latest_return_date = order_date + timedelta(days=30)

    if datetime.now() <= latest_return_date:
        return True
    return False

def find_order(order_id):
    conn, cur = None, None 
    try:
        conn = psycopg2.connect(os.getenv("DATABASE_URL"))
        cur = conn.cursor()

        query = "select order_id, order_date from orders where order_id = %s"

        cur.execute(query, (order_id,))

        result = cur.fetchone()

        if not result:
            return None 
        else:
            order_id, order_date = result
            return {"order_id": order_id, "order_date": order_date}
    except psycopg2.Error as e:
        print(f"DB Error: {e}")
        return None 

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()    

