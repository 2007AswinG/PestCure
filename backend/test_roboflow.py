import base64
import requests

from app.config import settings


image_path = r".\uploads\07c54920-44fe-476e-b95d-0f7ede4e0b49.jpg"

with open(image_path, "rb") as f:
    image_bytes = f.read()

image_base64 = base64.b64encode(image_bytes).decode("utf-8")

url = (
    f"{settings.ROBOFLOW_API_URL}/"
    f"{settings.ROBOFLOW_WORKSPACE}/"
    f"workflows/"
    f"{settings.ROBOFLOW_WORKFLOW_ID}"
)

payload = {
    "api_key": settings.ROBOFLOW_API_KEY,
    "inputs": {
        "image": {
            "type": "base64",
            "value": image_base64
        }
    }
}

print("URL:", url)
print("Image size:", len(image_bytes))
print("Sending request...")

response = requests.post(
    url,
    json=payload,
    timeout=180
)

print("STATUS:", response.status_code)
print("RESPONSE:")
print(response.text)
