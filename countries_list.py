import pandas as pd

countries_shortcuts = ["US", "IE", "FR", "GB", "CH", "NL", "JP", "CA", "LU", "DE", "JE", "ES", "BE", "AT", "PT", "DK"]
countries_full = ["USA", "Irsko", "Francie", "Velká Británie", "Švýcarsko", "Nizozemsko", "Japonsko", "Kanada",
                  "Lucembursko", "Německo", "Jersey", "Španělsko", "Belgie", "Rakousko", "Portugalsko", "Dánsko"]
countries_data = pd.DataFrame({'shortcuts': countries_shortcuts, 'full names': countries_full})

#jednotné kurzy za rok 2025 jsou níže
USD_UFX = 21.84
GBX_UFX = 0.288
GBP_UFX = GBX_UFX * 100
EUR_UFX = 24.66
CHF_UFX = 26.33
DKK_UFX = 3.3
CAD_UFX = 15.61
CZK_UFX = 1

currencies_list = ["USD", "GBX", "GBP", "EUR", "CHF", "DKK", "CAD", "CZK"]
unified_forex = [USD_UFX, GBX_UFX, GBP_UFX, EUR_UFX, CHF_UFX, DKK_UFX, CAD_UFX, CZK_UFX]
currencies_data = pd.DataFrame({'name': currencies_list, 'value': unified_forex})




