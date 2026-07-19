from flask import Flask, request, Response
import requests
import json

app = Flask(__name__)

# ============ সুপার প্রিটি-প্রিন্ট ক্লাস ============
class SuperPrettyPrint:
    """১০০% গ্যারান্টি সহ প্রিটি-প্রিন্ট"""
    
    @staticmethod
    def print(data, title="📊 Output"):
        print("\n" + "="*70)
        print(f"🌟 {title}")
        print("="*70)
        
        if isinstance(data, dict):
            SuperPrettyPrint._print_dict(data)
        elif isinstance(data, list):
            SuperPrettyPrint._print_list(data)
        else:
            print(f"📦 {data}")
        
        SuperPrettyPrint._credit()
        print("="*70 + "\n")
    
    @staticmethod
    def _print_dict(data, indent=0, prefix=""):
        for key, value in data.items():
            if isinstance(value, dict):
                print(f"{'  '*indent}📁 {prefix}{key}:")
                SuperPrettyPrint._print_dict(value, indent+1)
            elif isinstance(value, list):
                print(f"{'  '*indent}📋 {prefix}{key}:")
                for idx, item in enumerate(value, 1):
                    if isinstance(item, dict):
                        print(f"{'  '*(indent+1)}📦 Item {idx}:")
                        SuperPrettyPrint._print_dict(item, indent+2)
                    else:
                        print(f"{'  '*(indent+1)}• {item}")
            else:
                print(f"{'  '*indent}🔑 {prefix}{key}: {value}")
    
    @staticmethod
    def _print_list(data):
        for idx, item in enumerate(data, 1):
            if isinstance(item, dict):
                print(f"\n📦 Item {idx}:")
                SuperPrettyPrint._print_dict(item, 1)
            else:
                print(f"  {idx}. {item}")
    
    @staticmethod
    def _credit():
        print("\n" + "-"*70)
        print("💎 DEVELOPED BY:   𝐄𝐓𝐇𝐈𝐂𝐈𝐀𝐋 𝐇𝐀𝐂𝐊𝐄𝐑 𝐁𝐃")
        print("🔗 GitHub: github.com/cyberarafatofficial")
        print("-"*70)

# ============ JSON Response Helper ============
def json_response(data, status=200):
    """ensure_ascii=False দিয়ে Unicode ঠিকমতো দেখাবে"""
    return Response(
        json.dumps(data, ensure_ascii=False, indent=2),
        status=status,
        mimetype='application/json'
    )

# ============ প্লেয়ার ইনফো ফাংশন ============
def get_player_info(uid):
    
    print(f"\n🔍 Searching for UID: {uid}")
    print("⏳ Fetching data...\n")
    
    cookies = {
        '_ga': 'GA1.1.1888232907.1784476251',
        '_fbp': 'fb.1.1784476254609.426618107901467136',
        '_ga_9F1KGGRJHY': 'GS2.1.s1784476250$o1$g1$t1784478261$j14$l0$h0',
        'source': 'mb',
        'region': 'MY',
        'language': 'en',
        'mspid2': '8d5f934c47edce49ca9790f8511bc402',
        'datadome': 'eRO01gj9QPAGBWX8h0xgSHWPCgsd80oaMvZv7VKxGUWH5ALsRAeW0vc~K6KPXLmmwKbJagFva0oc0C5R4hQwdEayjaO4hrBxxXjvkQE1o9zJZcIXg3a_O6p8iARihRKL',
        'session_key': 'olpqtf7sm3vgh2ti2c7r3su8tp7035wl',
    }

    headers = {
        'Accept-Language': 'en-US,en;q=0.9',
        'Connection': 'keep-alive',
        'Origin': 'https://shop2game.com',
        'Referer': 'https://shop2game.com/app/100067/idlogin',
        'User-Agent': 'Mozilla/5.0 (Linux; Android 11; Redmi Note 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Mobile Safari/537.36',
        'accept': 'application/json',
        'content-type': 'application/json',
        'sec-ch-ua': '"Chromium";v="107", "Not=A?Brand";v="24"',
        'sec-ch-ua-mobile': '?1',
        'sec-ch-ua-platform': '"Android"',
        'x-datadome-clientid': '6h5F5cx_GpbuNtAkftMpDjsbLcL3op_5W5Z-npxeT_qcEe_7pvil2EuJ6l~JlYDxEALeyvKTz3~LyC1opQgdP~7~UDJ0jYcP5p20IQlT3aBEIKDYLH~cqdfXnnR6FAL0',
    }

    json_data = {
        'app_id': 100067,
        'login_id': uid,
        'app_server_id': 0,
    }

    try:
        res = requests.post('https://shop2game.com/api/auth/player_id_login',
                          cookies=cookies, headers=headers, json=json_data)

        if res.status_code != 200 or not res.json().get('nickname'):
            error_data = {
                "❌ Status": "Error",
                "Message": "ID NOT FOUND",
                "UID": uid
            }
            SuperPrettyPrint.print(error_data, "❌ Player Not Found")
            return {"error": "ID NOT FOUND"}

        player_data = res.json()
        
        nickname = player_data.get('nickname', 'N/A')
        region = player_data.get('region', 'N/A')
        message = player_data.get('message', 'N/A')

        ban_url = f'https://ff.garena.com/api/antihack/check_banned?lang=en&uid={uid}'
        ban_response = requests.get(ban_url, headers={
            'User-Agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36',
            'Accept': 'application/json, text/plain, */*',
        })

        ban_status = "Unknown"
        try:
            ban_data = ban_response.json()
            ban_status = ban_data.get('ban_status', 'Unknown')
        except:
            pass

        result = {
            "🎮 Player Info": {
                "🆔 UID": uid,
                "👤 Nickname": nickname,
                "🌍 Region": region,
                "📝 Message": message if message != 'N/A' else "No message"
            },
            "🚫 Ban Status": ban_status,
            "💎 Credit": {
                "Developer": "𝐄𝐓𝐇𝐈𝐂𝐈𝐀𝐋 𝐇𝐀𝐂𝐊𝐄𝐑 𝐁𝐃",
                "GitHub": "github.com/cyberarafatofficial"
            }
        }

        SuperPrettyPrint.print(result, "🎯 Player Information Found!")
        
        return {
    "success": True,
    "uid": uid,
    "nickname": nickname,
    "region": region,
    "ban_status": ban_status,
    "api_owner": "ETHICAL HACKER BD"  # ← এটা add করো
}

    except Exception as e:
        error_data = {
            "❌ Error": str(e),
            "UID": uid
        }
        SuperPrettyPrint.print(error_data, "❌ Error Occurred")
        return {"error": str(e)}

# ============ ফ্লাস্ক রাউট ============
@app.route('/nickname', methods=['GET'])
def nickname():
    
    print("\n" + "="*70)
    print("🚀 AUTO PRETTY-PRINT SYSTEM v3.0")
    print("="*70)
    print("🔥 প্রতিটি রেসপন্স প্রিটি-প্রিন্ট হবে!")
    print("💎 𝐄𝐓𝐇𝐈𝐂𝐈𝐀𝐋 𝐇𝐀𝐂𝐊𝐄𝐑 𝐁𝐃")
    print("="*70 + "\n")
    
    uid = request.args.get('uid') or request.args.get('id')
    
    if not uid:
        error = {"error": "UID required", "example": "/nickname?uid=123456789"}
        SuperPrettyPrint.print(error, "❌ Missing UID")
        return json_response(error, 400)
    
    result = get_player_info(uid)
    
    if "error" in result:
        return json_response(result, 404)
    
    return json_response(result)

@app.route('/')
def home():
    home_data = {
        "🚀 Service": "Player Info Checker with Auto Pretty-Print",
        "💎 Developer": "𝐄𝐓𝐇𝐈𝐂𝐈𝐀𝐋 𝐇𝐀𝐂𝐊𝐄𝐑 𝐁𝐃",
        "🔗 GitHub": "github.com/cyberarafatofficial",
        "📦 Version": "3.0.0",
        "📌 Usage": "/nickname?uid=YOUR_UID"
    }
    
    SuperPrettyPrint.print(home_data, "🏠 Welcome to Player Info API")
    return json_response(home_data)

# ============ রান ============
if __name__ == '__main__':
    print("\n" + "🔥"*35)
    print("🚀 STARTING SERVER WITH SUPER PRETTY-PRINT")
    print("🔥"*35)
    print("\n📌 Server: http://0.0.0.0:5000")
    print("📌 Example: http://0.0.0.0:5000/nickname?uid=4484910527")
    print("\n💎 CREDIT: 𝐄𝐓𝐇𝐈𝐂𝐈𝐀𝐋 𝐇𝐀𝐂𝐊𝐄𝐑 𝐁𝐃")
    print("🔗 GitHub: github.com/cyberarafatofficial")
    print("\n" + "="*70 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
