from socket import *

# Create TCP socket
serverSocket = socket(AF_INET, SOCK_STREAM)

# Allow reuse of the port if restarted
serverSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)

# Bind to ANY free port (Windows-safe)
serverSocket.bind(('', 0))

# Get the actual port assigned by Windows
serverPort = serverSocket.getsockname()[1]

serverSocket.listen(1)

print(f"--- Google Ads RTB Server is Live on PORT {serverPort} ---")

keyword_rates = {
    "SHOES": 2.50,
    "SHIRTS": 1.50,
    "WATCHES": 5.00,
    "MAKEUP": 2.00,

    "HOSTING": 15.00,
    "VPN": 8.50,
    "LAPTOP": 10.00,
    "IPHONE": 12.00,

    "LOANS": 40.00,
    "INSURANCE": 50.00,
    "CRYPTO": 25.00,
    "APARTMENT": 20.00,

    "PLUMBER": 18.00,
    "DENTIST": 30.00,
    "TUTOR": 5.00
}

while True:
    connectionSocket, addr = serverSocket.accept()
    print(f"Client connected: {addr}")

    menu_list = "\n--- AVAILABLE AD SLOTS & BASE RATES ---\n"
    for key, val in keyword_rates.items():
        menu_list += f"- {key} (Min: ${val})\n"

    menu_list += "\n[Format Example: SHOES 3.5]\nEnter your Bid: "
    connectionSocket.send(menu_list.encode())

    try:
        data = connectionSocket.recv(1024).decode().strip().upper()
        parts = data.split()

        if len(parts) != 2:
            raise ValueError("Invalid format")

        keyword, bid_str = parts
        bid_amount = float(bid_str)

        if keyword in keyword_rates:
            min_price = keyword_rates[keyword]

            if bid_amount >= min_price:
                msg = (
                    f"\n>>> CONGRATULATIONS! <<<\n"
                    f"Your Ad for '{keyword}' is LIVE.\n"
                    f"You bid ${bid_amount} (Reserve: ${min_price})."
                )
            else:
                msg = (
                    f"\n>>> BID FAILED <<<\n"
                    f"Your bid of ${bid_amount} is too low.\n"
                    f"Reserve Price: ${min_price}."
                )
        else:
            msg = "Error: This keyword does not exist."

    except ValueError:
        msg = "Format Error! Use: KEYWORD PRICE (e.g., LAPTOP 12.5)"
    except Exception as e:
        msg = f"System Error: {str(e)}"

    connectionSocket.send(msg.encode())
    connectionSocket.close()
