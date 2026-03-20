\# 📈 Binance Futures Testnet Trading Bot



A simplified Python-based trading bot that interacts with the \*\*Binance Futures Testnet (USDT-M)\*\*.

It supports placing and managing orders via a clean CLI interface, with structured logging and error handling.



\---



\## 🚀 Features



\### ✅ Core Features



\* Place \*\*MARKET\*\* and \*\*LIMIT\*\* orders

\* Supports both \*\*BUY\*\* and \*\*SELL\*\*

\* Input via CLI (arguments + interactive prompts)

\* Displays:



&#x20; \* Order summary

&#x20; \* Order response (orderId, status, executedQty, avgPrice)

&#x20; \* Success / failure messages



\### 🧠 Additional Features (Bonus)



\* Enhanced CLI UX using \*\*Typer + Rich\*\*

\* Structured logging (requests, responses, errors)

\* Automatic order status refetch after placement

\* Order status checker

\* Cancel open orders

\* Retry mechanism for order updates



\---



\## 🏗️ Project Structure



```

trading\_bot/

│

├── bot/

│   ├── \_\_init\_\_.py

│   ├── client.py          # Binance API wrapper

│   ├── orders.py          # Order logic

│   ├── validators.py      # Input validation

│   ├── logging\_config.py  # Logging setup

│

├── cli.py                 # CLI entry point

├── config.py              # API config loader

├── requirements.txt

├── README.md

└── logs/

&#x20;   └── trading.log

```



\---



\## ⚙️ Setup Instructions



\### 1. Clone the repository



```

git clone <your-repo-url>

cd trading\_bot

```



\---



\### 2. Create virtual environment



\*\*Windows\*\*



```

python -m venv venv

venv\\Scripts\\activate

```



\*\*Linux/Mac\*\*



```

python3 -m venv venv

source venv/bin/activate

```



\---



\### 3. Install dependencies



```

pip install -r requirements.txt

```



\---



\### 4. Setup environment variables



Create a `.env` file in the root directory:



```

BINANCE\_API\_KEY=your\_testnet\_api\_key

BINANCE\_API\_SECRET=your\_testnet\_secret

BASE\_URL=https://testnet.binancefuture.com

```



⚠️ Use \*\*Binance Futures Testnet credentials only\*\*



\---



\## ▶️ Usage



\### 🔹 Place Order



\#### Using CLI arguments:



```

python cli.py order --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001

```



\#### Interactive mode:



```

python cli.py order

```



\---



\### 🔹 Check Order Status



```

python cli.py status --symbol BTCUSDT --order-id <order\_id>

```



\---



\### 🔹 Cancel Order



```

python cli.py cancel --symbol BTCUSDT --order-id <order\_id>

```



\---



\## 🧪 Example Outputs



\### MARKET Order (Executed)



```

✅ Order Filled Successfully

Order ID: 123456

Status: FILLED

Executed Qty: 0.001

Average Price: 64000

```



\---



\### LIMIT Order (Pending)



```

⏳ Order Placed (Pending Execution)

Note: LIMIT order executes only when market reaches your price

```



\---



\## 🧾 Logging



Logs are stored in:



```

logs/trading.log

```



\### Example log:



```

2026-03-20 | INFO | ORDER\_REQUEST | symbol=BTCUSDT side=BUY type=LIMIT qty=0.002 price=60000

2026-03-20 | INFO | API\_REQUEST | endpoint=/fapi/v1/order ...

2026-03-20 | INFO | API\_RESPONSE | orderId=12345 status=NEW ...

2026-03-20 | INFO | ORDER\_UPDATE | orderId=12345 status=FILLED ...

2026-03-20 | INFO | ORDER\_SUCCESS | orderId=12345 completed

```



\---



\## ⚠️ Important Notes



\* This project uses \*\*Binance Futures Testnet\*\*

\* No real funds are used

\* LIMIT orders may remain in `NEW` state until price conditions are met

\* MARKET orders typically execute instantly



\---



\## 📦 Requirements



```

requests

typer

python-dotenv

rich

```



\---



\## 🧠 Assumptions



\* User has a valid Binance Futures Testnet account

\* API keys are correctly configured

\* System time is synchronized (required for Binance API)



\---



\## 🏁 Summary



This project demonstrates:



\* Clean modular architecture

\* Secure API integration

\* Robust error handling

\* Professional logging practices

\* User-friendly CLI design



\---



\## 📌 Future Improvements



\* Stop-Limit / OCO orders

\* Web UI dashboard

\* Real-time price tracking

\* Strategy automation



\---



\## 👨‍💻 Author



Ayush Kumar



\---



