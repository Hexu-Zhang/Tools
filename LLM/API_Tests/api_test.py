import requests
import json

API_KEY = ""
url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"

headers = {
    'Content-Type': 'application/json',
    'Authorization': f'Bearer {API_KEY}'
}

body = {
    "model": "qwen-max",
    "input": {
        "messages": [
            {
                "role": "user",
                "content": "请帮我写一个快速排序算法的Python代码示例。"
            }
        ]
    },
    "parameters": {
        "result_format": "message"
    }
}

try:
    response = requests.post(url, headers=headers, data=json.dumps(body))
    response.raise_for_status()  # 如果请求失败 (例如状态码不是2xx), 会抛出异常

    # 5. 处理响应
    result = response.json()

    # 打印完整的返回结果，方便调试
    print("--- 完整的API返回结果 ---")
    print(json.dumps(result, indent=2, ensure_ascii=False))

    # 提取并打印模型生成的内容
    if result.get("output") and result["output"].get("choices"):
        content = result["output"]["choices"][0]["message"]["content"]
        print("\n--- 模型生成的内容 ---")
        print(content)
    else:
        print("\n--- 未能获取有效内容，请检查返回结果 ---")
        print(result)


except requests.exceptions.RequestException as e:
    print(f"请求出错: {e}")
except json.JSONDecodeError as e:
    print(f"解析JSON响应失败: {e}")
    print(f"收到的原始响应内容: {response.text}")