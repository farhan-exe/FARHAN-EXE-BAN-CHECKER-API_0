from flask import Flask, request, Response
import requests
import json

app = Flask(__name__)

def check_banned(player_id):
    url = f"https://ff.garena.com/api/antihack/check_banned?lang=en&uid={player_id}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
        "Accept": "application/json, text/plain, */*",
        "referer": "https://ff.garena.com/en/support/",
        "x-requested-with": "B6FksShzIgjfrYImLpTsadjS86sddhFH"
    }

    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json().get("data", {})
            is_banned = data.get("is_banned", 0)
            period = data.get("period", 0)

            result = {
                "owner": {
                    "credit": "FARHAN EXE",
                    "apiowner": "FARHAN",
                    "youtube": "https://www.youtube.com/@FARHAN_EXE",
                    "discord": "https://www.discord.gg/Dj6A2HRWyS"
                },
                "output": {
                    "status": "success",
                    "uid": str(player_id),
                    "is_banned": str(is_banned),
                    "ban_period": str(period)
                }
            }
            return Response(json.dumps(result, indent=4), mimetype="application/json")
        
        else:
            error_result = {
                "owner": {
                    "credit": "FARHAN EXE",
                    "apiowner": "FARHAN",
                    "youtube": "https://www.youtube.com/@FARHAN_EXE",
                    "discord": "https://www.discord.gg/Dj6A2HRWyS"
                },
                "output": {
                    "status": "error"
                }
            }
            return Response(json.dumps(error_result, indent=4), mimetype="application/json")

    except Exception as e:
        return Response(json.dumps({"error": str(e)}), mimetype="application/json")

@app.route("/apis/check_ban", methods=["GET"])
def bancheck():
    player_id = request.args.get("uid", "")

    if not player_id:
        return Response(json.dumps({"error": "UID parameter is missing"}), mimetype="application/json")

    return check_banned(player_id)

if __name__ == "__main__":
    app.run(debug=True, port=4070)