# krishisetu
https://smart-agriculture-app-57qttpldryc29qmz3xzwfw.streamlit.app/

Run with `streamlit run app.py`.

The Advanced Dashboard includes a live current-temperature card. It asks for
browser location permission and retrieves the reading from Open-Meteo; location
access requires a secure context such as HTTPS or localhost.

## Crop image assessment

The local crop catalogue is in `data/crops_database.py`; it is not an
authoritative pesticide-label or treatment database. The image assessment uses
Gemini Vision when configured with a `GEMINI_API_KEY` environment variable or a
key entered in the app's password field. The key is optional and should never
be committed to source control or shared in chat. Without it, the app asks for
missing crop context or directs the farmer to a Krishi Vigyan Kendra (KVK) or
local agricultural officer instead of generating an offline diagnosis.

No verified treatment-label documents are bundled. Do not provide a chemical
product, dose, or pre-harvest interval unless a current, authoritative source
for the crop and location has been connected and checked.
