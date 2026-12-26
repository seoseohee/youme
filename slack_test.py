import json
import os
import requests

# 환경변수 SLACK_WEBHOOK_URL에 자신의 Slack Incoming Webhook 주소를 넣고 실행
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL", "")

def send_slack_message(text):
    """Slack으로 메시지 보내기"""
    if not SLACK_WEBHOOK_URL:
        print("⚠️ SLACK_WEBHOOK_URL 환경변수가 없습니다.")
        return
    payload = {
        "text": text,
        "username": "맛송이 봇 🤖",
        "icon_emoji": ":cherry_blossom:"
    }
    try:
        response = requests.post(SLACK_WEBHOOK_URL, data=json.dumps(payload))
        if response.status_code == 200:
            print("✅ Slack 메시지 전송 성공!")
        else:
            print(f"⚠️ Slack 전송 실패: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"🚨 Slack 전송 중 오류 발생: {e}")

if __name__ == "__main__":
    # 테스트 메시지
    send_slack_message("테스트 메시지입니다! 🎉")
