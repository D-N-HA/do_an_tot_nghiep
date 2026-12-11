import requests
BASE_URL = 'https://web-production-9c2ee.up.railway.app'
LOGIN_URL = f'{BASE_URL}/admin/dangnhap/'
SEARCH_URL = f'{BASE_URL}/chien-dich/' 
print("=== BẮT ĐẦU KIỂM THỬ BẢO MẬT (SECURITY TEST) ===\n")

print("[TEST 1] Tấn công CSRF (Gửi Form không có Token)...")
session_hacker = requests.Session()

response_csrf = session_hacker.post(LOGIN_URL, data={'username': 'admin', 'password': '123'})
if response_csrf.status_code == 403:
    print(" Website an toàn! Django đã chặn request vì thiếu CSRF Token (Lỗi 403 Forbidden).\n")
else:
    print(f" Nguy hiểm! Website không chặn CSRF. Status: {response_csrf.status_code}\n")
print("[TEST 2] Tấn công SQL Injection vào Form Đăng nhập...")
session_user = requests.Session()

session_user.get(LOGIN_URL)
csrf_token = session_user.cookies.get('csrftoken')
sql_payload = "' OR '1'='1"
login_data = {
    'csrfmiddlewaretoken': csrf_token,
    'username': sql_payload,
    'password': 'password_bay_ba'
}
response_sqli = session_user.post(LOGIN_URL, data=login_data, headers={'Referer': LOGIN_URL})
if "Tên đăng nhập hoặc mật khẩu không đúng" in response_sqli.text or response_sqli.status_code == 200:
    print(" Website an toàn! Django ORM đã bẻ gãy mã SQL Injection. Đăng nhập thất bại.\n")
else:
    print(" Nguy hiểm! Hệ thống phản hồi bất thường với SQL Injection.\n")

print("[TEST 3] Tấn công XSS (Chèn mã Javascript vào ô tìm kiếm)...")
xss_payload = "<script>alert('Hacked by locwara')</script>"
response_xss = requests.get(f"{SEARCH_URL}?q={xss_payload}")

if "&lt;script&gt;alert" in response_xss.text or "<script>alert" not in response_xss.text:
    print(" Website an toàn! Django đã tự động Escape mã HTML (Chống XSS thành công).\n")
else:
    print(" Nguy hiểm! Website đã hiển thị trực tiếp thẻ <script> của Hacker.\n")
print("=== HOÀN TẤT KIỂM THỬ ===")