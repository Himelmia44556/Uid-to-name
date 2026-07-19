from flask import Flask, request, Response
import requests
import json

app = Flask(__name__)

# ============ рж╕рзБржкрж╛рж░ ржкрзНрж░рж┐ржЯрж┐-ржкрзНрж░рж┐ржирзНржЯ ржХрзНрж▓рж╛рж╕ ============
class SuperPrettyPrint:
    """рззрзжрзж% ржЧрзНржпрж╛рж░рж╛ржирзНржЯрж┐ рж╕рж╣ ржкрзНрж░рж┐ржЯрж┐-ржкрзНрж░рж┐ржирзНржЯ"""
    
    @staticmethod
    def print(data, title="ЁЯУК Output"):
        print("\n" + "="*70)
        print(f"ЁЯМЯ {title}")
        print("="*70)
        
        if isinstance(data, dict):
            SuperPrettyPrint._print_dict(data)
        elif isinstance(data, list):
            SuperPrettyPrint._print_list(data)
        else:
            print(f"ЁЯУж {data}")
        
        SuperPrettyPrint._credit()
        print("="*70 + "\n")
    
    @staticmethod
    def _print_dict(data, indent=0, prefix=""):
        for key, value in data.items():
            if isinstance(value, dict):
                print(f"{'  '*indent}ЁЯУБ {prefix}{key}:")
                SuperPrettyPrint._print_dict(value, indent+1)
            elif isinstance(value, list):
                print(f"{'  '*indent}ЁЯУЛ {prefix}{key}:")
                for idx, item in enumerate(value, 1):
                    if isinstance(item, dict):
                        print(f"{'  '*(indent+1)}ЁЯУж Item {idx}:")
                        SuperPrettyPrint._print_dict(item, indent+2)
                    else:
                        print(f"{'  '*(indent+1)}тАв {item}")
            else:
                print(f"{'  '*indent}ЁЯФС {prefix}{key}: {value}")
    
    @staticmethod
    def _print_list(data):
        for idx, item in enumerate(data, 1):
            if isinstance(item, dict):
                print(f"\nЁЯУж Item {idx}:")
                SuperPrettyPrint._print_dict(item, 1)
            else:
                print(f"  {idx}. {item}")
    
    @staticmethod
    def _credit():
        print("\n" + "-"*70)
        print("ЁЯТО DEVELOPED BY:   ЁЭРДЁЭРУЁЭРЗЁЭРИЁЭРВЁЭРИЁЭРАЁЭРЛ ЁЭРЗЁЭРАЁЭРВЁЭРКЁЭРДЁЭРС ЁЭРБЁЭРГ")
        print("ЁЯФЧ GitHub: github.com/cyberarafatofficial")
        print("-"*70)

# ============ JSON Response Helper ============
def json_response(data, status=200):
    """ensure_ascii=False ржжрж┐ржпрж╝рзЗ Unicode ржарж┐ржХржорждрзЛ ржжрзЗржЦрж╛ржмрзЗ"""
    return Response(
        json.dumps(data, ensure_ascii=False, indent=2),
        status=status,
        mimetype='application/json'
    )

# ============ ржкрзНрж▓рзЗржпрж╝рж╛рж░ ржЗржиржлрзЛ ржлрж╛ржВрж╢ржи ============
def get_player_info(uid):
    
    print(f"\nЁЯФН Searching for UID: {uid}")
    print("тП│ Fetching data...\n")
    
    cookies = {
        '_ga': 'GA1.1.2123120599.1674510784',
        '_fbp': 'fb.1.1674510785537.363500115',
        '_ga_7JZFJ14B0B': 'GS1.1.1674510784.1.1.1674510789.0.0.0',
        'source': 'mb',
        'region': 'MA',
        'language': 'ar',
        '_ga_TVZ1LG7BEB': 'GS1.1.1674930050.3.1.1674930171.0.0.0',
        'datadome': '6h5F5cx_GpbuNtAkftMpDjsbLcL3op_5W5Z-npxeT_qcEe_7pvil2EuJ6l~JlYDxEALeyvKTz3~LyC1opQgdP~7~UDJ0jYcP5p20IQlT3aBEIKDYLH~cqdfXnnR6FAL0',
        'session_key': 'efwfzwesi9ui8drux4pmqix4cosane0y',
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
                "тЭМ Status": "Error",
                "Message": "ID NOT FOUND",
                "UID": uid
            }
            SuperPrettyPrint.print(error_data, "тЭМ Player Not Found")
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
            "ЁЯОо Player Info": {
                "ЁЯЖФ UID": uid,
                "ЁЯСд Nickname": nickname,
                "ЁЯМН Region": region,
                "ЁЯУЭ Message": message if message != 'N/A' else "No message"
            },
            "ЁЯЪл Ban Status": ban_status,
            "ЁЯТО Credit": {
                "Developer": "ЁЭРДЁЭРУЁЭРЗЁЭРИЁЭРВЁЭРИЁЭРАЁЭРЛ ЁЭРЗЁЭРАЁЭРВЁЭРКЁЭРДЁЭРС ЁЭРБЁЭРГ",
                "GitHub": "github.com/cyberarafatofficial"
            }
        }

        SuperPrettyPrint.print(result, "ЁЯОп Player Information Found!")
        
        return {
    "success": True,
    "uid": uid,
    "nickname": nickname,
    "region": region,
    "ban_status": ban_status,
    "api_owner": " BD71_HIMEL"  # тЖР ржПржЯрж╛ add ржХрж░рзЛ
}

    except Exception as e:
        error_data = {
            "тЭМ Error": str(e),
            "UID": uid
        }
        SuperPrettyPrint.print(error_data, "тЭМ Error Occurred")
        return {"error": str(e)}

# ============ ржлрзНрж▓рж╛рж╕рзНржХ рж░рж╛ржЙржЯ ============
@app.route('/nickname', methods=['GET'])
def nickname():
    
    print("\n" + "="*70)
    print("ЁЯЪА AUTO PRETTY-PRINT SYSTEM v3.0")
    print("="*70)
    print("ЁЯФе ржкрзНрж░рждрж┐ржЯрж┐ рж░рзЗрж╕ржкржирзНрж╕ ржкрзНрж░рж┐ржЯрж┐-ржкрзНрж░рж┐ржирзНржЯ рж╣ржмрзЗ!")
    print("ЁЯТО ЁЭРДЁЭРУЁЭРЗЁЭРИЁЭРВЁЭРИЁЭРАЁЭРЛ ЁЭРЗЁЭРАЁЭРВЁЭРКЁЭРДЁЭРС ЁЭРБЁЭРГ")
    print("="*70 + "\n")
    
    uid = request.args.get('uid') or request.args.get('id')
    
    if not uid:
        error = {"error": "UID required", "example": "/nickname?uid=123456789"}
        SuperPrettyPrint.print(error, "тЭМ Missing UID")
        return json_response(error, 400)
    
    result = get_player_info(uid)
    
    if "error" in result:
        return json_response(result, 404)
    
    return json_response(result)

@app.route('/')
def home():
    home_data = {
        "ЁЯЪА Service": "Player Info Checker with Auto Pretty-Print",
        "ЁЯТО Developer": "ЁЭРДЁЭРУЁЭРЗЁЭРИЁЭРВЁЭРИЁЭРАЁЭРЛ ЁЭРЗЁЭРАЁЭРВЁЭРКЁЭРДЁЭРС ЁЭРБЁЭРГ",
        "ЁЯФЧ GitHub": "github.com/cyberarafatofficial",
        "ЁЯУж Version": "3.0.0",
        "ЁЯУМ Usage": "/nickname?uid=YOUR_UID"
    }
    
    SuperPrettyPrint.print(home_data, "ЁЯПа Welcome to Player Info API")
    return json_response(home_data)

# ============ рж░рж╛ржи ============
if __name__ == '__main__':
    print("\n" + "ЁЯФе"*35)
    print("ЁЯЪА STARTING SERVER WITH SUPER PRETTY-PRINT")
    print("ЁЯФе"*35)
    print("\nЁЯУМ Server: http://0.0.0.0:5000")
    print("ЁЯУМ Example: http://0.0.0.0:5000/nickname?uid=4484910527")
    print("\nЁЯТО CREDIT: ЁЭРДЁЭРУЁЭРЗЁЭРИЁЭРВЁЭРИЁЭРАЁЭРЛ ЁЭРЗЁЭРАЁЭРВЁЭРКЁЭРДЁЭРС ЁЭРБЁЭРГ")
    print("ЁЯФЧ GitHub: github.com/cyberarafatofficial")
    print("\n" + "="*70 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
