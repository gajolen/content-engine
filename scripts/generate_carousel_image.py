import json
import urllib.request
import os

api_key = os.environ.get("MINIMAX_API_KEY", "")

prompt = """A cinematic medium shot of a focused individual working intently at a desktop computer monitor in a softly lit modern office space. The person is seated at a desk, looking towards the screen which emits a subtle, cool glow. The screen is partly seen from behind. They are dressed in smart-casual, textured knitwear in sophisticated, muted tones such as deep slate blue, charcoal, or dark taupe, accented with a delicate necklace. The office environment features a professional yet comfortable atmosphere with blurred elements in the background, including a large green plant, light-colored wooden shelving, and daylight environment with indirect sunlight. The overall color palette is a sophisticated mix of deep greys, warm browns, muted greens, and soft cool tones, carefully selected to complement a light grey surrounding. Shallow depth of field keeps the subject in sharp focus while the background recedes into a soft bokeh. The image has a calm, focused, and professional mood with natural textures and realistic details."""

data = json.dumps({
    "model": "image-01",
    "prompt": prompt,
    "aspect_ratio": "16:9",
    "n": 1
}).encode()

req = urllib.request.Request(
    "https://api.minimaxi.chat/v1/image_generation",
    data=data,
    headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
)

with urllib.request.urlopen(req) as resp:
    result = json.loads(resp.read())
    image_url = result["data"]["image_urls"][0]
    print(f"Generated image URL: {image_url}")

output_path = "/home/phunix/Projects/content-engine/carousel-posts/3/card-image.png"
urllib.request.urlretrieve(image_url, output_path)
print(f"Saved to: {output_path}")