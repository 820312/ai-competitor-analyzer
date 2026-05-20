import os

from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv
import requests

from prompt import build_prompt

load_dotenv()

app = Flask(__name__)

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/compare", methods=["POST"])
def compare():
    data = request.get_json()
    product_a_desc = data.get("product_a_desc", "").strip()
    product_b_desc = data.get("product_b_desc", "").strip()

    if not product_a_desc or not product_b_desc:
        return jsonify({"error": "请填写两个产品的功能描述"}), 400

    prompt = build_prompt(product_a_desc, product_b_desc)

    try:
        resp = requests.post(
            DEEPSEEK_API_URL,
            headers={
                "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "deepseek-chat",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.1,
            },
            timeout=60,
        )
        resp.raise_for_status()
        result = resp.json()
        content = result["choices"][0]["message"]["content"]

        # 分离 Markdown 表格和总结
        markdown_table = content
        summary = ""

        if "## 总结" in content:
            parts = content.split("## 总结", 1)
            markdown_table = parts[0].strip()
            summary = ("## 总结" + parts[1]).strip()
        elif "##总结" in content:
            parts = content.split("##总结", 1)
            markdown_table = parts[0].strip()
            summary = ("## 总结" + parts[1]).strip()

        return jsonify({
            "markdown_table": markdown_table,
            "summary": summary,
        })

    except requests.exceptions.Timeout:
        return jsonify({"error": "API 请求超时，请稍后重试"}), 504
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"API 请求失败: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
