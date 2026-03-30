import requests # This library lets Python talk to the internet

def get_crypto_prices():
    # The URL for the CoinGecko API
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd"
    
    print("--- 🪙 Fetching Live Market Data ---")
    
    try:
        response = requests.get(url)
        data = response.json()
        
        # Displaying the data cleanly
        print(f"Bitcoin (BTC):  ${data['bitcoin']['usd']:,}")
        print(f"Ethereum (ETH): ${data['ethereum']['usd']:,}")
        print(f"Solana (SOL):   ${data['solana']['usd']:,}")
        print("-----------------------------------")
        
    except Exception as e:
        print(f"❌ Error: Could not connect to the API. {e}")

if __name__ == "__main__":
    get_crypto_prices()