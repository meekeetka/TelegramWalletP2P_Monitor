from dotenv import load_dotenv
import os


load_dotenv()  

# ───────────────────────────────────────
#          Hастройки
# ───────────────────────────────────────

API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise ValueError("API_KEY не найден в .env или в переменных окружения!")

CRYPTO          = os.getenv("CRYPTO")
FIAT            = os.getenv("FIAT")
MIN_AMOUNT      = int(os.getenv("MIN_AMOUNT"))
MAX_AMOUNT      = int(os.getenv("MAX_AMOUNT")) 
REFRESH_SECONDS = int(os.getenv("REFRESH_SECONDS"))


if MIN_AMOUNT < 100:
    print("Предупреждение: MIN_AMOUNT слишком маленький, минимум 100 для UAH")

