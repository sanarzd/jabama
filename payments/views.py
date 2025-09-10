from django.http import JsonResponse
import json
import os 

def payments_list(request):
    file_path = os.path.join(os.path.dirname(__file__), "data", "transactions.json")
    with open(file_path, "r", encoding="utf-8") as f:
            transactions = json.load(f)

    return JsonResponse(transactions, safe=False) 
