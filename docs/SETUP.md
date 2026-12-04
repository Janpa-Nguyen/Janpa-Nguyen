# Cài đặt Janpa GitHub Profile V10

## 1. Cài đặt giao diện

1. Giải nén ZIP. Không upload chính file ZIP.
2. Vào https://github.com/Janpa-Nguyen/Janpa-Nguyen. Nếu chưa có repo này, tạo tại https://github.com/new, chọn Public, tên chính xác `Janpa-Nguyen`.
3. Nếu dùng V2, sao lưu README và assets hiện tại. Đảm bảo không ghi đè các file riêng của bạn.
4. Upload toàn bộ nội dung trong thư mục đã giải nén vào gốc repo. Phải có `README.md`, `assets/`, `generated/`, `scripts/`, `docs/`, `.github/workflows/refresh-profile.yml`. Không tạo thêm lớp thư mục bao ngoài.
5. Commit vào default branch (thường là `main`). Vào https://github.com/Janpa-Nguyen để xem.

GitHub web upload có thể không nhận thư mục ẩn `.github`. Nếu thiếu file workflow, chọn **Add file → Create new file**, nhập tên `.github/workflows/refresh-profile.yml`, rồi dán nội dung file tương ứng trong ZIP. Dùng GitHub Desktop hoặc Git cũng được.

## 2. Bật thống kê tự động (tùy chọn)

- Mở tab Actions trong repo profile. Enable workflows nếu GitHub yêu cầu.
- Chọn `Refresh engineering telemetry` → Run workflow → chọn default branch → Run workflow.
- Khi job thành công, bốn SVG trong `generated/` được cập nhật. Lịch chạy mỗi thứ Tư lúc 02:23 UTC (09:23 giờ Việt Nam), có thể bị GitHub trì hoãn.
- Workflow chỉ chạy trong repo `Janpa-Nguyen/Janpa-Nguyen`, sử dụng token GitHub Actions có sẵn, yêu cầu `contents: write` để commit ảnh vào repo. Không cần cung cấp token cá nhân cho bộ thiết kế này. Nếu chính sách tài khoản/repo không cho phép token ghi, hoặc API GraphQL không cấp quyền, job có thể thất bại. Kiểm tra log Actions; không cấp quyền rộng hơn hoặc chia sẻ token công khai. Có thể giữ phần README tĩnh hoặc xóa mục telemetry trong README.
- Lỗi API không tạo số liệu giả. Ảnh hiện có được giữ nguyên; ngày cập nhật ghi trên telemetry. Với lần đầu, hiện `AWAITING FIRST SYNC`. GitHub có thể tự tắt lịch định kỳ sau thời gian dài không hoạt động; kiểm tra tab Actions nếu không cập nhật.
- Project metrics: repo công khai do tài khoản sở hữu, không phải fork, không tính repo profile. Contributions: dữ liệu lịch đóng góp GitHub API trả về, gồm các tổng số hạn chế nếu được GitHub công khai theo thiết lập của bạn. Không phải số commit riêng lẻ.

## 3. Tùy chỉnh

- Chỉnh sở thích kỹ thuật trong mục 02 README để phản ánh đúng năng lực, không phải danh sách kỹ năng đã được xác minh.
- Link UAV dựa trên tên repo đã xuất hiện trong V2. Hình drone là minh họa khái niệm, không phải bản vẽ thật.
- Thêm URL portfolio khi đã có địa chỉ triển khai công khai. Không dùng đường dẫn file máy tính cá nhân.
- Sửa banner: thay PNG trong assets, hoặc chạy `python scripts/render_art.py` và `python scripts/render_mobile_art.py` trên môi trường có Pillow và font hệ thống phù hợp. Không cần chạy hai script thiết kế khi cài đặt GitHub.
- Nếu muốn bỏ chuyển động ở footer, đổi `signal-dark.gif` và `signal-light.gif` trong README thành `.png`. Biểu đồ SVG có chế độ reduced-motion nhưng hỗ trợ animation trên GitHub thực tế cần kiểm tra.

## 4. Nguồn tham khảo chính thức

- https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme
- https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github
- https://docs.github.com/en/graphql/reference/users
- https://github.com/actions/checkout

## 5. Phạm vi kiểm thử

Bản xem trước được dựng từ chính README trên trình duyệt Chromium, mô phỏng giao diện GitHub. Không phải screenshot tài khoản đã cập nhật. Workflow chưa chạy trên GitHub bằng tài khoản thật; các ảnh mặc định không chứa số liệu suy đoán. Bộ sinh biểu đồ được kiểm thử cục bộ bằng dữ liệu giả lập riêng, không đóng gói dữ liệu đó vào repo.
