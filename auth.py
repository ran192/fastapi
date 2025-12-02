from fastapi import HTTPException

# 目前只有兩種 API Key
VALID_KEYS = {
    "SPSS": ["reliability", "transformation", "merge", "one_sample", "independent", "paired"],
    "Topics": []  # 預留功能
}

def verify_api_key(api_key: str):
    api_key_upper = api_key.upper()
    if api_key_upper not in VALID_KEYS:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return api_key_upper
