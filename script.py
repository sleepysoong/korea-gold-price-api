import requests
import json

def get_gold_price():
    """
    한국금거래소 API를 호출하여 순금 가격을 가져와요.

    Returns:
        list: [살 때 가격(int), 팔 때 가격(int)]
    """
    url = "https://apiserver.koreagoldx.co.kr/api/price/lineUp/list"
    payload = {
        "srchDt": "5M",
        "type": "Au",
        "dataDateStart": "",
        "dataDateEnd": ""
    }
    headers = {
        'Content-Type': 'application/json'
    }

    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        response.raise_for_status()  # 요청이 성공했는지 확인
        data = response.json()

        if data and 'lineUpVal' in data and data['lineUpVal']:
            # 목록의 첫 번째 항목이 가장 최신 가격 정보
            latest_price = data['lineUpVal'][0]
            buy_price = int(latest_price.get('spure', 0))
            sell_price = int(latest_price.get('ppure', 0))
            return [buy_price, sell_price]
        else:
            return "오류: API 응답에서 가격 정보를 찾을 수 없어요."

    except requests.exceptions.RequestException as e:
        return f"오류: API 요청에 실패했어요: {e}"
    except (ValueError, KeyError) as e:
        return f"오류: API 응답을 파싱할 수 없어요: {e}"

if __name__ == "__main__":
    price = get_gold_price()
    if isinstance(price, list):
        print(f"오늘의 순금 시세:")
        print(f"살 때: {price[0]:,}원")
        print(f"팔 때: {price[1]:,}원")
    else:
        print(price)
