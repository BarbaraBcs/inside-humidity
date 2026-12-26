# Inside Humidity API

## Beskrivning

Detta är ett Python-API byggt med FastAPI för att ta emot och hämta mätningar av luftfuktighet inomhus.

API:et är baserat på funktionaliteten för Inside Humidity från grupprojektet. Det kan ta emot mätdata från lärarens tillhandahållna Climate Relay.

Mätningarna lagras i minnet. API:et sparar den senaste giltiga mätningen.

## Projektstruktur

```text
inside-humidity-api/
│
├── Endpoints/
│   └── humidity_endpoints.py
├── Models/
│   ├── humidity_request.py
│   └── humidity_response.py
├── Services/
│   └── humidity_service.py
├── Repositories/
│   └── humidity_repository.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Skapa och aktivera en virtuell miljö:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

Installera nödvändiga paket:

```powershell
py -m pip install fastapi uvicorn
```

## Starta API:et

Starta applikationen från projektmappen:

```powershell
py -m uvicorn main:app --reload
```

API:et körs på:

`http://127.0.0.1:8000`

Den interaktiva API-dokumentationen finns på:

`http://127.0.0.1:8000/docs`

## API-endpoints

| Metod | Endpoint | Beskrivning |
|---|---|---|
| POST | `/api/measurements/inside/humidity` | Tar emot en luftfuktighetsmätning |
| GET | `/api/measurements/inside/humidity` | Hämtar den senaste luftfuktighetsmätningen |

## Format för inkommande data

POST-endpointen tar emot JSON med följande fält:

```json
{
  "deviceId": "inside-humi-dht11",
  "type": "humidity",
  "location": "inside",
  "value": 35,
  "unit": "%",
  "timestamp": "2026-12-25T22:24:34+01:00"
}
```

## Validering

API:et validerar inkommande mätningar.

- Enhetens ID får inte vara tomt eller enbart innehålla mellanslag.
- Mättypen måste vara `humidity`.
- Platsen måste vara `inside`.
- Luftfuktigheten måste vara mellan 0 och 100.
- Enheten måste vara `%`.
- Tidsstämpeln måste innehålla information om tidszon.

Ogiltiga mätningar avvisas och sparas inte.

## Lagring

API:et använder ett in-memory-repository.

Det lagrar den senaste giltiga luftfuktighetsmätningen. Om ingen mätning har tagits emot returnerar GET-endpointen HTTP 404.

Den lagrade mätningen försvinner när applikationen stängs av.

## Testning

Manuell testning genomfördes med hjälp av FastAPI:s interaktiva dokumentation på `/docs`.

Följande tester genomfördes:

| Test | Förväntat resultat | Faktiskt resultat |
|---|---|---|
| GET innan någon mätning tagits emot | 404 | 404 |
| Ta emot en giltig mätning | Lyckat svar | Lyckat |
| Luftfuktighet -1 | 422 | 422 |
| Luftfuktighet 101 | 422 | 422 |
| Felaktig enhet (`°C`) | 400 | 400 |
| Felaktig plats (`outside`) | 400 | 400 |
| Felaktig mättyp (`temperature`) | 400 | 400 |
| Tomt enhets-ID | 400 | 400 |
| Tidsstämpel utan tidszon | 400 | 400 |
| Ogiltiga mätningar skriver inte över den senaste giltiga mätningen | Tidigare giltigt värde finns kvar | 38 % fanns kvar |

Climate Relay startades även via PowerShell. En luftfuktighetsmätning från reläet kunde hämtas via Python-API:et.

## Användning av AI

ChatGPT användes som stöd under utvecklingen för att förklara Python, FastAPI, projektstruktur och validering. ChatGPT användes även som stöd vid dokumentation.