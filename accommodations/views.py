from django.http import JsonResponse
import jdatetime

def accommodation_list(request):
    today = jdatetime.date.today()
    
    accommodations = [
        {"name": "هتل آرمان", "address": "تهران", "base_price": 1000},
        {"name": "هتل سنتی ایرانی", "address": "اصفهان", "base_price": 2000},
        {"name": "اقامتگاه کوهستانی", "address": "ماسال", "base_price": 1500},
    ]
    
    holidays = [
        jdatetime.date(today.year, 1, 1),
        jdatetime.date(today.year, 12, 29),
    ]
    
    data = []
    for item in accommodations:
        price = item["base_price"]
        if today in holidays:
            price *= 1.2
        elif today.weekday() in [5,6]:
            price *= 0.8
        data.append({
            "name" : item["name"],
            "address" : item["address"],
            "price" : round(price, 2)
        })
    return JsonResponse(data, safe=False)