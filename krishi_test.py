import sys
sys.path.insert(0, r'C:\Users\satyam\Desktop\krishi_setu-main\krishi_setu-main')
from modules.krishisarthi import get_krishisarthi_response

# Test with a simple query
result = get_krishisarthi_response(
    "गेहू में पीला रतुआ लग रहा है क्या करूँ?",
    "en",
    None,
    location="Maharashtra, India"
)
print("Result type:", type(result))
print("Result keys:", result.keys() if isinstance(result, dict) else "N/A")
if 'response' in result:
    print("Response:", result['response'][:200])
if 'diagnosis' in result:
    print("Diagnosis:", result['diagnosis'][:200])
if 'source' in result:
    print("Source:", result['source'])