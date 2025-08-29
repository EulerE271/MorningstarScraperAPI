import morningstar
import sys

# Säkerställer att terminalen använder UTF-8 för utskrifter
sys.stdout.reconfigure(encoding='utf-8')

# Hämtar ISIN från kommandoradsargumentet
isin = sys.argv[1]

# Skapar en instans av Helper-klassen och hämtar data
morningstarHelper = morningstar.Helper(isin=isin)
morningstarHelper.get_data()
