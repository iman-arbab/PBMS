# Personal Budget Management System

import requests
from bs4 import BeautifulSoup

#----------------------------------------------------------------------------------------------------------------
#Bakhsh Taiin Risk (OK-OK-NO)

age = int(input("Enter your age: "))

if age < 18 :
    low_risk_ok = 0.2
    medium_risk_ok = 0.6
    high_risk_ok = 0.2

elif 18 <= age <= 30 :
    low_risk_ok = 0.3
    medium_risk_ok = 0.55
    high_risk_ok = 0.15

elif 30 < age <= 50 :
    low_risk_ok = 0.4
    medium_risk_ok = 0.5
    high_risk_ok = 0.1

elif 50 < age :
    low_risk_ok = 0.6
    medium_risk_ok = 0.35
    high_risk_ok = 0.05

#-----------------------------------------------------------------------------------------------------------------------
#Bakhsh Vorodi Gereftan (OK-OK-NO)

house_value = int(input("Enter your house estimated value in Tomans: "))
car_value = int(input("Enter your car estimated value in Tomans: "))
bank_value = int(input("Enter your bank account balance in Tomans: "))

foreign_currency = True

if foreign_currency:
    usd_amount = int(input("Enter your US Dollar balance: "))
    eur_amount = int(input("Enter your Euro balance: "))
    gbp_amount = int(input("Enter your Pound balance: "))

stock_value = int(input("Enter your shares total value in Tomans: "))

silver_amount = float(input("Enter the weight of your silver in grams: "))

gold = True

if gold:
    gold_18_amount = float(input("Enter the weight of your gold in grams: "))
    tamam_seke_amount = int(input("Enter the number of your tamam sekes: "))
    nim_seke_amount = int(input("Enter the number of your nim sekes: "))
    rob_seke_amount = int(input("Enter the number of your rob sekes: "))
    
crypto = True

if crypto:
    btc_amount = float(input("Enter your Bitcoin balance: "))
    eth_amount = float(input("Enter your Ethereum balance: "))

#----------------------------------------------------------------------------------------------------------------
#Bakhsh Check Kardan Internet (OK-OK-NO(loading...))

def check_internet():
    try:
        requests.get("https://www.google.com", timeout=3)
        return True
    except requests.ConnectionError:
        return False

if not check_internet():
    print("No internet connection.")
    exit()

#----------------------------------------------------------------------------------------------------------------------------------
#Bakhsh Geimat Gozari (OK-OK-OK)

#Arz ha

url = 'https://tejaratnews.com/%D9%82%DB%8C%D9%85%D8%AA-%DB%8C%D9%88%D8%B1%D9%88'
headers = {'User-Agent': 'Mozilla/5.0'}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

table = soup.find('table')
rows = table.find_all('tr')

prices = {}

for row in rows:
    cols = row.find_all('td')
    if len(cols) >= 2:
        name = cols[0].get_text(strip=True)
        price = cols[1].get_text(strip=True).replace(",", "")
        prices[name] = price

eur_price = int(prices.get("یورو", "0").replace(",", ""))
usd_price = int(prices.get("دلار", "0").replace(",", ""))
gbp_price = int(prices.get("پوند", "0").replace(",", ""))

#Noghre va tala

if silver_amount :
    url = "https://www.tgju.org/profile/silver_999"
    headers = { "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    price_tag = soup.find("span", {"data-col": "info.last_trade.PDrCotVal"})
    if price_tag:
        silver_price = int(price_tag.text.strip().replace(",", "")) / 10
    else:
      print("قیمت پیدا نشد.")
else :
    silver_price = 0


if gold:

    url = 'https://tejaratnews.com/قیمت-طلا'
    headers = {'User-Agent': 'Mozilla/5.0'}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    table = soup.find('table')
    rows = table.find_all('tr')

    prices = {}

    for row in rows:
        cols = row.find_all('td')
        if len(cols) >= 2:
            name = cols[0].get_text(strip=True)
            price = cols[1].get_text(strip=True).replace(",", "")
            prices[name] = price

    gold_18_price = int(prices.get("طلا گرمی 18 عیار", "0").replace(",", ""))
    tamam_seke_price = int(prices.get("سکه بهار آزادی", "0").replace(",", ""))
    nim_seke_price = int(prices.get("نیم سکه", "0").replace(",", ""))
    rob_seke_price = int(prices.get("ربع سکه", "0").replace(",", ""))

#Crypto

if crypto :
    if btc_amount :
        url = 'https://api.coingecko.com/api/v3/simple/price'
        params = {
         'ids': 'bitcoin',
         'vs_currencies': 'usd'
        }

        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        btc_price = int(data['bitcoin']['usd']) * usd_price
    else :
        btc_price = 0

    if eth_amount :
        url = 'https://api.coingecko.com/api/v3/simple/price'
        params = {
         'ids': 'ethereum',
         'vs_currencies': 'usd'
        }

        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        eth_price = int(data['ethereum']['usd']) * usd_price
    else :
        eth_price = 0
    '''
    coin = input("Enter coin name:").lower()
    url = 'https://api.coingecko.com/api/v3/simple/price'
    params = {
        'ids': coin,
        'vs_currencies': 'usd'
    }

    response = requests.get(url, params=params)
    response.raise_for_status() # Raises error if the response is not 200
    data = response.json()
    print(coin + " price (USD):", data[coin]['usd'])
    '''
#----------------------------------------------------------------------------------------------------------------------------
#Bakhsh Mohasebat (OK-OK-OK)

currency_value = usd_amount * usd_price + eur_amount * eur_price + gbp_amount * gbp_price
all_golds_value = tamam_seke_amount * tamam_seke_price + nim_seke_amount * nim_seke_price + rob_seke_amount * rob_seke_price
crypto_value = btc_amount * btc_price + eth_amount * eth_price

low_risk = bank_value + car_value + house_value + currency_value
medium_risk = silver_amount * silver_price + stock_value + all_golds_value
high_risk = crypto_value

total = low_risk + medium_risk + high_risk

#----------------------------------------------------------------------------------------------------------------------------
#Bakhsh Khoroji (OK-OK-NO)

if total == 0:
    print("Total asset value is 0. Cannot calculate percentages.")
    exit()

print(f"\nTotal : {round(total)} Tomans")

print("\nCurrent Allocation:")
print(f"Low Risk: {round(low_risk/total * 100,1)}%")
print(f"Medium Risk: {round(medium_risk/total * 100,1)}%")
print(f"High Risk: {round(high_risk/total * 100,1)}%")

# =100 beshe jameshon!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
print("\nRecommended:")
print(f"Low Risk: {round(low_risk_ok * 100)}%")
print(f"Medium Risk: {round(medium_risk_ok * 100)}%")
print(f"High Risk: {round(high_risk_ok * 100)}%\n")

#----------------------------------------------------------------------------------------------------------------------------
#Bakhsh Pishnahad (OK-OK-NO)

def recommend(category, actual, target, examples):
    diff = round((target - actual) * 100, 1)
    if -2 < diff < 2:
        return f"{category} allocation is optimal."
    elif diff > 2:
        return f"Increase your {category} investments like {examples} by {diff}%"
    elif diff < -2:
        return f"Reduce your {category} investments like {examples} by {abs(diff)}%"
    
print("Recommendations:")
print(recommend("Low Risk", low_risk/total, low_risk_ok,"bank savings, foreign currencies, vehicles, and real estate assets"))
print(recommend("Medium Risk", medium_risk/total, medium_risk_ok,"stock, gold, and silver"))
print(recommend("High Risk", high_risk/total, high_risk_ok,"crypto"))