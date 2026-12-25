"""模擬示範：異常偵測 -> 風險評分 -> 自主自癒 -> 事件紀錄。

使用模擬數據，不涉及真實個資。
"""

import random

random.seed(42)


def risk_score(reading: dict) -> float:
    """簡化風險評分（0~1），僅供示範。"""
    score = 0.0
    if reading["temperature"] >= 37.5:
        score += 0.4
    if reading["device_trust"] < 0.5:
        score += 0.3
    if reading["network_anomaly"]:
        score += 0.3
    return min(score, 1.0)


def self_heal(reading: dict, score: float) -> list[str]:
    actions = []
    if score >= 0.7:
        actions += ["隔離裝置", "通知管理者人工確認"]
    elif score >= 0.4:
        actions += ["重新驗證身分", "更新防護規則", "加強監測"]
    else:
        actions += ["紀錄正常狀態"]
    return actions


for i in range(5):
    reading = {
        "temperature": round(random.uniform(36.0, 38.5), 1),
        "device_trust": round(random.random(), 2),
        "network_anomaly": random.random() < 0.3,
    }
    score = risk_score(reading)
    print(f"#{i + 1} 讀值={reading} 風險={score:.2f} 動作={self_heal(reading, score)}")
