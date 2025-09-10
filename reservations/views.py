from django.http import JsonResponse
import jdatetime

def reservations_list(request):
    today = jdatetime.date.today()
    reservations = [
        {"name": "هتل آرمان", "date": jdatetime.date(today.year, today.month, today.day)},       
        {"name": "هتل سنتی ایرانی", "date": jdatetime.date(today.year, today.month, today.day+2)}, 
        {"name": "اقامتگاه کوهستانی", "date": jdatetime.date(today.year, today.month, today.day-3)}, 
    ]
    
    data = []
    for item in reservations:
        if item["date"] == today:
            status = 0
        elif item["date"] < today:
            status = -1
        else:
            status = 1
            
        data.append({
            "name" : item["name"],
            "date" : item["date"].strftime("%Y-%m-%d"),
            "status" : status
        })
        
    return JsonResponse(data, safe=False)