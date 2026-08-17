# Phần 1. Phát hiện lỗi

## Lỗi 1: Điều kiện phân quyền sai trong `require_admin()`

File gốc dùng `current_user["role"] == "admin" or current_user["is_active"]`, nghĩa là
bất kỳ user nào đang active cũng vượt qua được kiểm tra quyền admin.

**Test case chứng minh:** Test case 1
```
DELETE /admin/courses/1
Authorization: Bearer user-token
```
Kỳ vọng `403 Forbidden`, thực tế trả về `200 OK`.

## Lỗi 2: Middleware bắt buộc header Authorization với mọi request

`authentication_middleware` kiểm tra header `authorization` cho tất cả request, kể cả
endpoint public như `/health`.

**Test case chứng minh:** Test case 2
```
GET /health
```
Kỳ vọng `200 OK`, thực tế trả về `401 Unauthorized`.

## Lỗi 3: Middleware chặn cả request OPTIONS (CORS preflight)

Middleware không có ngoại lệ cho method `OPTIONS`, khiến trình duyệt gửi preflight
request bị middleware trả `401` trước khi CORSMiddleware kịp xử lý.

**Test case chứng minh:** Test case 3
```
OPTIONS /courses
Origin: http://localhost:5173
Access-Control-Request-Method: GET
```
Kỳ vọng: không yêu cầu JWT, có header CORS phù hợp. Thực tế: `401`.

## Lỗi 4: Cấu hình CORS cho phép mọi nguồn (`allow_origins=["*"]`)

Kết hợp với `allow_credentials=True` là cấu hình sai (trình duyệt sẽ từ chối), đồng thời
vi phạm yêu cầu chỉ cho hai frontend `http://localhost:3000` và `http://localhost:5173`
được kết nối.

**Test case chứng minh:** Test case 4
```
Origin: https://unknown-website.com
```
Kỳ vọng: không có `Access-Control-Allow-Origin` cho origin này, nhưng cấu hình `*` sẽ
phản chiếu lại mọi origin.

## Lỗi phụ: `locked-token` vẫn truy cập được API bảo vệ

`get_current_user()` chỉ kiểm tra token có tồn tại hay không, không kiểm tra
`is_active`, nên tài khoản bị khóa (`locked-token`) vẫn đi qua được các endpoint yêu cầu
đăng nhập.
