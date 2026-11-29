from pathlib import Path
root=Path(__file__).resolve().parents[1]
html=(root/"index.html").read_text(encoding="utf-8")
thank=(root/"thanks.html").read_text(encoding="utf-8")
for path,text in [("index",html),("thanks",thank)]:
    assert "VIN KITCHEN" not in text and "VIN Kitchen" not in text, f"Old brand in {path}"
    assert "vinkitchen.cabinetosai.com" not in text, f"Old domain in {path}"
    assert "vkkitchen.cabinetosai.com" in text, f"New domain absent in {path}"
    assert 'assets/vk-kitchen-logo.svg' in text, f"New logo absent in {path}"
assert "VK%20Kitchen%20Enquiry" in html
assert "vinkitchencab@gmail.com" in html
assert 'assets/vk-favicon.svg' in html
for asset in ["assets/vk-kitchen-logo.svg","assets/vk-favicon.svg"]:
    assert (root/asset).is_file(), f"Missing {asset}"
print("PASS: VK Kitchen brand, logo, favicon, Gmail, canonical domain and thank-you page")
