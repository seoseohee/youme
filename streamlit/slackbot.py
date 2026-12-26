import streamlit as st
import requests
import json
import os

# 웹훅 주소는 비밀번호와 같으므로 코드에 적지 않고 환경변수로 받는다
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL", "")

def send_slack_message(text):
    if not SLACK_WEBHOOK_URL:
        return  # 웹훅을 설정하지 않았으면 알림 없이 넘어간다
    payload = {
        "text": text,
        "username": "맛송이 봇 🤖",
        "icon_emoji": ":cherry_blossom:"
    }
    try:
        response = requests.post(SLACK_WEBHOOK_URL, data=json.dumps(payload))
        if response.status_code != 200:
            st.warning(f"⚠️ 슬랙 전송 실패: {response.status_code} - {response.text}")
    except Exception as e:
        st.error(f"🚨 슬랙 전송 중 오류 발생: {e}")
