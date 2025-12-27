from datetime import datetime, timedelta

def date_in_future(integer):
    current_date = datetime.now()

    if type(integer) == int:
        future_date = current_date + timedelta(days=integer)
        return future_date.strftime('%d-%m-%Y %H:%M:%S')
    else:
        return current_date.strftime('%d-%m-%Y %H:%M:%S')
