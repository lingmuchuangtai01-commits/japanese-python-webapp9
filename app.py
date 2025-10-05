from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "日本語Python実行アプリがRenderで起動しました！🎉"

if __name__ == "__main__":
    # Renderでは固定ポート10000を使う
    app.run(host="0.0.0.0", port=10000)
