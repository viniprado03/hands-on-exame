def group_consultants(consultants_list):
    grouped = {}
    
    for consultant in consultants_list:
        company = consultant['company']
        if company not in grouped:
            grouped[company] = []
        grouped[company].append(consultant)

    return grouped

if __name__ == "__main__":
    consultants = [
        {"name": "Peyton Turner", "company": "Walker, Inc."},
        {"name": "Isaias Fritsch", "company": "Walker, Inc."},
        {"name": "Susana Wilderman", "company": "Nolan, Inc."}
    ]
    import json
    result = group_consultants(consultants)
    print(json.dumps(result, indent=2))