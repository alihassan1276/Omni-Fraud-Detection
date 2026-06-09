import re
import json

def parse(response_text):
    result = {}
    verdict_match = re.search(r'"verdict"\s*:\s*"([^"]+)"', response_text, re.IGNORECASE)
    if verdict_match:
        result["verdict"] = verdict_match.group(1)

    conf_match = re.search(r'"confidence"\s*:\s*(\d+)', response_text)
    if conf_match:
        result["confidence"] = int(conf_match.group(1))

    fake_match = re.search(r'"fake_score"\s*:\s*(\d+)', response_text)
    if fake_match:
        result["fake_score"] = int(fake_match.group(1))

    real_match = re.search(r'"real_score"\s*:\s*(\d+)', response_text)
    if real_match:
        result["real_score"] = int(real_match.group(1))

    reasoning_match = re.search(r'"reasoning"\s*:\s*"([^"\\]*(?:\\.[^"\\]*)*)', response_text)
    if reasoning_match:
        result["reasoning"] = reasoning_match.group(1)

    return result

txt1 = '{"verdict": "FRAUDULENT", "confidence": 95, "fake_score": 95, "real'
print(parse(txt1))

txt2 = '```json\n{"verdict": "FRAUDULENT", "confidence": 95, "fake_score": 95, "real_score": 5, "reasoning": "The document is a digitally generated template'
print(parse(txt2))
