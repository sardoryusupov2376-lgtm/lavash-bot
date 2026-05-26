import os

# =====================================================
#   LAVASH CENTER BOT - KONFIGURATSIYA
# =====================================================

# Railway da Environment Variables ishlatiladi
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# Admin Telegram ID
ADMIN_IDS = list(map(int, os.environ.get("ADMIN_IDS", "123456789").split(",")))

# Kafe ma'lumotlari
CAFE_NAME = "🫓 Lavash Center"
CAFE_ADDRESS = "Toshkent sh., Chilonzor tumani, Bunyodkor ko'chasi 15"
CAFE_PHONE = "+998 90 123 45 67"
CAFE_LOCATION_LAT = 41.2995
CAFE_LOCATION_LON = 69.2401

WORKING_HOURS = {
    "Dushanba - Juma": "09:00 - 22:00",
    "Shanba":           "10:00 - 23:00",
    "Yakshanba":        "10:00 - 22:00",
}

# Yetkazib berish narxi (so'm)
DELIVERY_PRICE = 10000

# Minimal buyurtma summasi (so'm)
MIN_ORDER_AMOUNT = 30000

# Buyurtmalar kanali
ORDERS_CHANNEL_ID = int(os.environ.get("ORDERS_CHANNEL_ID", "-1003808339728"))

# Ma'lumotlar fayllari
DATA_DIR = "data"
MENU_FILE = f"{DATA_DIR}/menu.json"
ORDERS_FILE = f"{DATA_DIR}/orders.json"
USERS_FILE = f"{DATA_DIR}/users.json"
