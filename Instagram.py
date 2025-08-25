print("""
██╗███╗   ██╗███████╗████████╗ █████╗
██║████╗  ██║██╔════╝╚══██╔══╝██╔══██╗
██║██╔██╗ ██║███████╗   ██║   ███████║
██║██║╚██╗██║╚════██║   ██║   ██╔══██║
██║██║ ╚████║███████║   ██║   ██║  ██║
╚═╝╚═╝  ╚═══╝╚══════╝   ╚═╝   ╚═╝  ╚═╝
Instagram Security Tester (nasa sec) (Legal Use Only)
""")
def check_ban_risk(self, action_count=10, delay=5):
    """شبیه‌سازی فعالیت کاربر برای بررسی ریسک بن شدن"""
    print(f"[!] Testing ban risk for @{self.username}...")
    for i in range(1, action_count + 1):
        try:
            # شبیه‌سازی درخواست به صفحات مختلف
            url = f"{self.base_url}{self.username}/"
            response = self.session.get(url, headers=self.headers, proxies=self.proxies)
            
            if response.status_code == 200:
                print(f"[{i}/{action_count}] Request successful (No ban yet)")
            elif response.status_code == 429:
                print(f"[!] Rate Limit Detected (Risk of ban!)")
                return True
            else:
                print(f"[!] Unexpected Status Code: {response.status_code}")
            
            time.sleep(delay + random.uniform(1, 3))  # تأخیر تصادفی
        except Exception as e:
            print(f"[!] Error: {str(e)}")
            return True
    return False

def osint_scan(self):
    """جمع‌آوری اطلاعات عمومی از پروفایل"""
    try:
        url = f"{self.base_url}{self.username}/?__a=1"
        response = self.session.get(url, headers=self.headers, proxies=self.proxies)
        
        if response.status_code == 200:
            data = response.json()
            print(f"[+] OSINT Data for @{self.username}:")
            print(f"  - Followers: {data['graphql']['user']['edge_followed_by']['count']}")
            print(f"  - Posts: {data['graphql']['user']['edge_owner_to_timeline_media']['count']}")
        else:
            print(f"[!] Failed to fetch data (Status: {response.status_code})")
    except Exception as e:
        print(f"[!] OSINT Scan Error: {str(e)}")
username = input("[?] Enter Instagram username to test: ")
tool = InstagramTester(username, use_proxy=True)

# تست ریسک بن
if tool.check_ban_risk():
    print("[!] High risk of ban detected! Reduce request rate.")
else:
    print("[+] No ban risk detected under current settings.")

# جمع‌آوری اطلاعات عمومی
tool.osint_scan()
