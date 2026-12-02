import os
import requests
from playwright.sync_api import sync_playwright

# 保存图片文件夹
SAVE_DIR = "../jd_images"
os.makedirs(SAVE_DIR, exist_ok=True)

# 目标页面URL
URL = "https://rem.mjd.com/page/homelike?od=3&re_dcp=215m2D2ZOw&traffic_source=1004&bd_vid=&ylabtest=0&uabt=981_14193_1_0&cu=true&utm_source=haosou-search&utm_medium=cpc&utm_campaign=t_26276..."

headers_img = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Referer": "https://rem.mjd.com/"
}


def download_img(img_url, idx):
    try:
        resp = requests.get(img_url, headers=headers_img, timeout=10)
        path = os.path.join(SAVE_DIR, f"{idx}.jpg")
        with open(path, "wb") as f:
            f.write(resp.content)
        print(f"✅ 已保存: {img_url}")
    except Exception as e:
        print(f"❌ 下载失败 {img_url}, {e}")


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # headless=True 无头后台运行
    page = browser.new_page()
    page.goto(URL, wait_until="networkidle")  # 等待页面全部加载完成

    # 【重点】你的xpath匹配商品图片容器
    # 匹配页面所有商品图片 <img>
    img_elements = page.locator("//div[contains(@class,'jd-pick-cont-item')]//img")
    count = img_elements.count()
    print(f"一共找到 {count} 张商品图片")

    for i in range(count):
        src = img_elements.nth(i).get_attribute("src")
        if src and src.startswith("http"):
            download_img(src, i)

    browser.close()
a = {}