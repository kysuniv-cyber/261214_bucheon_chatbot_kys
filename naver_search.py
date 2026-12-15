
import os
import re
import requests
from urllib.parse import quote
from dotenv import load_dotenv

load_dotenv()
NAVER_ID = os.getenv("NAVER_CLIENT_ID")
NAVER_SECRET = os.getenv("NAVER_CLIENT_SECRET")
LOCAL_URL = "https://openapi.naver.com/v1/search/local.json"


def clean_html(text):
    """<b>애견</b>카페 → 애견카페"""
    return re.sub(r"<[^>]+>", "", text)


def search_places(region, keyword, count=5):
    """지역 + 검색어로 네이버 지역 검색. (결과 리스트, 오류 메시지) 반환"""
    query = f"{region} {keyword}"
    headers = {"X-Naver-Client-Id": NAVER_ID, "X-Naver-Client-Secret": NAVER_SECRET}
    params = {"query": query, "display": count, "sort": "random"}

    try:
        res = requests.get(LOCAL_URL, headers=headers, params=params, timeout=5)
        res.raise_for_status()
    except requests.RequestException as e:
        return [], f"네이버 검색 API 오류: {e}"

    places = []
    for item in res.json().get("items", []):
        name = clean_html(item["title"])
        address = item.get("roadAddress") or item.get("address", "")
        places.append({
            "name": name,
            "category": item.get("category", ""),
            "address": address,
            "map_link": f"https://map.naver.com/p/search/{quote(name)}",
        })
    return places, None


def format_places(places, region, keyword):
    """검색 결과를 마크다운으로 정리 (AI 답변과 구분)"""
    if not places:
        return f"🔍 **'{region} {keyword}'** 검색 결과가 없어요. 지역이나 검색어를 바꿔 보세요."
    lines = [f"#### 📍 네이버 검색 결과 · {region} {keyword}", ""]
    for i, p in enumerate(places, 1):
        lines.append(f"**{i}. {p['name']}**  ·  {p['category']}  ")
        lines.append(f"🏠 {p['address']}  ")
        lines.append(f"[🗺️ 네이버 지도에서 보기]({p['map_link']})")
        lines.append("")
    lines.append("> 🐾 반려견 동반 가능 여부와 운영시간은 방문 전 꼭 확인해 주세요.")
    return "\n".join(lines)


if __name__ == "__main__":
    places, error = search_places("부천", "애견카페")
    print(error if error else format_places(places, "부천", "애견카페"))