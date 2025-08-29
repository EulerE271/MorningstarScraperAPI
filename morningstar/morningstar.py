import requests


class Helper:

    def __init__(self, isin=None):
        # HTTP-headrar som används vid anropet till Morningstar
        self.headers = {
            'authority': 'tools.morningstar.co.uk',
            'accept': 'application/json, text/plain, */*',
            'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
            'origin': 'https://www.morningstar.se',
            'referer': 'https://www.morningstar.se/se/screener/fund.aspx',
            'sec-ch-ua': '"Not.A/Brand";v="8", "Chromium";v="114", "Google Chrome";v="114"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"macOS"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'cross-site',
            'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',
        }

        # Parametrar som skickas med i API-anropet
        self.params = {
            'page': '1',
            'pageSize': '20',
            'sortOrder': 'ReturnM60 DESC',
            'outputType': 'json',
            'version': '1',
            'languageId': 'sv-SE',
            'currencyId': 'SEK',
            'universeIds': 'FOSWE$$ALL_5498',
            'securityDataPoints': 'SecId|Name|PriceCurrency|TenforeId|ReturnM0|ReturnM60|StandardDeviationM60|OngoingCharge|FundTNAV|StarRatingM255|Medalist_RatingNumber|SustainabilityRank|TrailingDate|ClosePrice|ReturnD1|ReturnW1|ReturnM1|ReturnM3|ReturnM6|ReturnM12|ReturnM36|ReturnM120|ReturnM180|MaxFrontEndLoad|MaximumExitCostAcquired|PerformanceFeeActual|FeeLevel|InitialPurchase|EquityStyleBox|BondStyleBox|AverageCreditQualityCode|EffectiveDuration|PortfolioDate|CollectedSRRI|MorningstarRiskM255|StandardDeviationM12|StandardDeviationM36|standardDeviationM120|Isin|ppmCode|TrackRecordExtension',
            'filters': '',
            'term': isin,
            'subUniverseId': '',
        }

    def get_data(self):
        # Skickar en GET-förfrågan till Morningstar API:t
        response = requests.get(
            'https://tools.morningstar.co.uk/api/rest.svc/klr5zyak8x/security/screener',
            params=self.params,
            headers=self.headers
        )

        # Konverterar svaret till en ordbok
        resp_dict = response.json()

        # Hämtar listan med rader (om några finns)
        rows = resp_dict.get('rows', [])

        # Om data finns, skriv ut namn och hela svaret
        if rows:
            first_row = rows[0]
            name = first_row.get('Name')
            print(f"Name: {name}")
            print(resp_dict)
