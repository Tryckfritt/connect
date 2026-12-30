"""Place a square design on a white tee. Python 3.10+, standard library only."""
import argparse
import json
import os
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

MCP = os.getenv("TRYCKFRITT_MCP", "https://tryckfritt.se/mcp")
DEMO = "https://tryckfritt.se/static/tryckfritt/logo/ikon.png"


def call(name, **arguments):
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
            "params": {"name": name, "arguments": arguments}}
    req = Request(MCP, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urlopen(req, timeout=90) as response:
        reply = json.load(response)
    if "error" in reply:
        raise RuntimeError(reply["error"]["message"])
    result = reply["result"]
    text = result["content"][0]["text"]
    if result.get("isError"):
        raise RuntimeError(text)
    return json.loads(text)


def preview(image, size=None):
    session = call("start_session")
    if "partner" in parse_qs(urlsplit(MCP).query, keep_blank_values=True):
        if session.get("partner") != "applied":
            raise RuntimeError("Partner attribution not applied. Check your code.")
        print("Partner applied")
    ws = session["workspace"]
    art = call("upload_artwork", workspace=ws, image_url=image)
    tee = next(g for g in call("list_garments")["garments"] if g["name"] == "Tee")
    white = next(c for c in tee["colors"] if c["name"] == "White")
    design = call("place_artwork", workspace=ws, artwork_id=art["artwork_id"],
                  product_id=tee["id"], color_id=white["id"],
                  x=0.32, y=0.22, width=0.36, height=0.36, width_mm=210)
    print("Preview:", design["preview_url"])
    print("Print size (mm):", design["print_size_mm"])
    print("Studio:", session["studio_url"])
    if size:
        order = call("request_order", workspace=ws, sizes={size: 1},
                     designs=[{"artwork_id": art["artwork_id"], "version": design["version"]}])
        print("Review and pay:", order["confirm_url"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", default=DEMO, help="Public URL of your design")
    parser.add_argument("--size", help="Prepare a review link for one shirt in this size")
    args = parser.parse_args()
    preview(args.image, args.size)
