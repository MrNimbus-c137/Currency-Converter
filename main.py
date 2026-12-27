import requests
import math
import json
from datetime import datetime,timedelta
from history import save_history,show_history

CACHE_FILE = 'api_cache.json'

def load_cache():
    try:
        with open(CACHE_FILE, "r") as file:
            data = json.load(file)
            return data if isinstance(data,dict) else {}
    except (FileNotFoundError,json.JSONDecodeError):
        return{}
    
def save_cache(cache):
    with open(CACHE_FILE, "w") as file:
        json.dump(cache,file, indent=2)
            
def is_expired(fetched_at, freshness_hour=6):
    dt = datetime.fromisoformat(fetched_at)
    age = datetime.now() - dt
    return age > timedelta(hours=freshness_hour)


def get_json(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as error:
        if error.response.status_code == 422:
            print('Unknown currency code. Check the codes and try again')
        else:
            print("We are unable to reach the server please try again later")
        return None
        
    except requests.exceptions.RequestException:
        print("Couldn't reach the Exchange service. Please check your connection.")
        return None



def get_rate(base, quote):
    key = f"{base}/{quote}"
    cache = load_cache()
    if key in cache and not is_expired(cache[key] ['fetched_at']):
        return cache [key] ['rate']
    url = f'https://api.frankfurter.dev/v2/rate/{base}/{quote}'
    data = get_json(url)
    


    if not data:
        if key in cache:
            print(f"Using saved rate from {cache[key]['fetched_at'][:10]}")
            return cache[key]['rate']
        return None
    else:
        rates = data.get('rate')
        if rates is None:
            return None

        cache [key] = {"rate": rates, "fetched_at": datetime.now().isoformat()}
        save_cache(cache)
        return rates
    

def get_amount():
    while True:
        text = input('Enter the amount (q to go back): ').strip()
        if text.lower() == 'q': return None
        try:
            amount = float(text) 
            if amount <= 0:
                print('The amount must be positive')
            elif not math.isfinite(amount):
                print('The amount must be a finite number and make sure its a number pal')
            else:
                return amount
        except ValueError:
            print('Please enter a number')


def convert(amount, rate):
    result = amount * rate
    return result
    
def get_currency(prompt):
    while True:
        code = input(prompt).strip().upper()
        if code == 'Q':
            return None
        if len(code) == 3 and code.isalpha():
            return code
        else: 
            print('Please enter a 3 letter code letters only')

        
def do_conversation():
    while True:
        base = get_currency('Enter the base currency (q to go back): ')
        if base is None:
            return None
        quote = get_currency('Enter the quote currency (q to go back): ')
        if quote is None:
            return None
        rate = get_rate(base,quote)
        if rate is not None:
            break

    amount = get_amount()
    if amount is None:
        return
    result = convert(amount,rate)
    print(f"{amount} {base} is {result:.2f} {quote}")
    entry_history = {"amount": amount, "base": base, "quote": quote, "result": result, "date_and_timestamp": datetime.now().isoformat()}
    save_history(entry_history)
        
def main():
    running = True
    while running:
        print('Menu ')
        print('1. Convert currency ')
        print('2. Show history ')
        print('3. Quit')
        choice = input('Please choose an option between 1-3: ').strip()
        if choice == '1':
            do_conversation()

            
        elif choice == '2':
            show_history()
        elif choice == '3':
            print('Goodbye ')
            running = False
        else:
            print('Please enter 1,2 or 3.')

if __name__ == "__main__":
    main()