from datetime import datetime

def get_days_from_today(date):
    date_object = datetime.strptime(date, "%Y-%m-%d").date()
    today_date = datetime.today().date()

    return (today_date - date_object).days


print(get_days_from_today("2026-06-14"))