import json

def load_history(path='history.json'):
    try:
        with open(path) as file:
            data = json.load(file)
        
        return data if isinstance(data,list) else []
    except (FileNotFoundError,json.JSONDecodeError):
            return[]

def save_history(entry, path='history.json'):
    history = load_history(path)
    history.append(entry)
    with open(path, 'w') as file:
        json.dump(history, file, indent=2)

def show_history(path='history.json'):
    history = load_history(path)
    if not history:    
        print('No history yet.')
        return
    for e in history:
        time = str(e.get('date_and_timestamp', ''))[:16].replace('T', ' ')

        print(f"{time} | {e.get('amount')} {e.get('base')} -> {e.get('result', 0) :.2f} { e.get('quote')}")
        