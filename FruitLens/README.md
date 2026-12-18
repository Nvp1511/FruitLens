# FruitLens | Phân loại ảnh cam và lựu

Web chạy trên máy cá nhân bằng Flask và MobileNetV2. Bản ZIP có mô hình đã huấn luyện, 9 nhãn và hai ảnh mẫu. Không cần mở Colab để dự đoán.

## 1. Lưu và chạy nhanh trên Windows

1. Cài Python 3.12 64-bit từ https://www.python.org/downloads/windows/ kèm Python Launcher. Kiểm tra trong PowerShell bằng `py -3.12 --version`.
2. Giải nén ZIP vào D:\Projects. Mở thư mục FruitLens có app.py và run.bat. Tránh lồng hai thư mục FruitLens.
3. Bấm đúp run.bat. Lần đầu cần Internet để cài thư viện, nên để trống vài GB. Nếu ổ C ít chỗ, có thể đặt PIP_CACHE_DIR trên ổ D theo phần 2.
4. Đợi trình duyệt mở http://127.0.0.1:5050. Giữ cửa sổ lệnh mở trong khi dùng. Chọn ảnh, kéo thả hoặc bấm ảnh mẫu. Xem ba điểm cao nhất, mở đủ 9 lớp hoặc bật bản đồ nhiệt.
5. Nhấn Ctrl+C trong cửa sổ lệnh để dừng. Lần sau chỉ cần mở run.bat.

## 2. Chạy và chỉnh sửa trong VS Code

Cài [VS Code](https://code.visualstudio.com/) và extension Python của Microsoft. Chọn File → Open Folder → D:\Projects\FruitLens. Mở Terminal → New Terminal và dùng PowerShell. Nếu đã chạy run.bat thành công thì chỉ cần dòng cuối sau khi dừng phiên cũ.

~~~powershell
$env:PIP_CACHE_DIR = 'D:\pip-cache'
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
~~~

Mở http://127.0.0.1:5050. Không dùng Live Server vì dự đoán cần tiến trình Python. Nhấn Ctrl+Shift+P → Python: Select Interpreter → chọn .venv. Dùng Ctrl+S để lưu. Sửa giao diện trong static/index.html rồi tải lại trang. Sửa app.py hoặc thay mô hình thì dừng và chạy lại Python.

## 3. Lưu lên GitHub

Cài [Git](https://git-scm.com/download/win), khởi động lại VS Code. Vào https://github.com/new tạo kho tên FruitLens, chọn Private để lưu cả mô hình và ảnh mẫu. Để trống README, .gitignore và license trên trang tạo kho. Sao chép URL HTTPS của kho. Tại thư mục có app.py chạy lần lượt trong PowerShell.

~~~powershell
git init
git branch -M main
git add .
git add -f model/best_model.keras static/cam.jpg static/luu.jpg
git status
git commit -m "Add FruitLens web app and trained MobileNetV2"
$repo = Read-Host "Dan URL HTTPS cua kho GitHub vua tao"
git remote add origin $repo
git push -u origin main
~~~

Đăng nhập GitHub khi được yêu cầu. Nếu Git báo thiếu danh tính, chạy hai lệnh sau rồi lặp lại từ git commit.

~~~powershell
git config user.name (Read-Host "Ten hien thi")
git config user.email (Read-Host "Email GitHub")
~~~

Lần sau lưu thay đổi bằng Ctrl+S rồi chạy các lệnh dưới đây.

~~~powershell
git add .
git status
git commit -m "Update FruitLens"
git push
~~~

Có thể dùng Source Control trong VS Code để xem thay đổi, Stage, Commit rồi Sync Changes. Trên máy mới dùng Git: Clone trong Ctrl+Shift+P, dán URL, mở thư mục rồi chạy run.bat.

**Nếu muốn làm portfolio công khai**, tạo kho mới từ bản giải nén sạch, bỏ dòng git add -f để giữ mô hình và ảnh mẫu ngoài Git. Người clone cần tự bổ sung model/best_model.keras và hai ảnh static/cam.jpg, static/luu.jpg để chạy đầy đủ. Chỉ công khai tài nguyên khi có quyền chia sẻ. Đổi kho riêng tư thành công khai sẽ làm lộ cả lịch sử tệp đã commit. GitHub lưu mã nguồn, địa chỉ 127.0.0.1 chỉ dùng trên máy chạy ứng dụng.

## 4. Mô hình và cách lưu từ Colab

- model/best_model.keras lấy từ MyDrive/Data_Fruits/fruit_models/orange_pomegranate_mobilenetv2_v1. Hai ảnh mẫu lấy từ thư mục test của 2_fruits.
- model/classes.json giữ thứ tự trong báo cáo phân loại và quy tắc sorted của notebook, kể cả tên gốc grenning. Tên tiếng Việt tương ứng nằm trong names ở app.py.
- 2Fruits.ipynb là bản notebook đã bỏ đầu ra và bổ sung lưu classes.json sau model.save. Nếu huấn luyện lại, tải notebook lên Colab, kiểm tra đường dẫn dữ liệu, sao lưu mô hình cũ trên Drive trước khi chạy vì notebook ghi cùng tên. Tải best_model.keras và classes.json cùng lần chạy, thay vào model/ và kiểm tra lại names nếu đổi nhãn. Không cần tải bộ dữ liệu lên GitHub.
- Ảnh được xoay theo EXIF, đổi RGB, resize bilinear 224 × 224 và chuyển float32. Lớp Rescaling nằm trong mô hình. Bản đồ CAM dùng đặc trưng trước Global Average Pooling và trọng số lớp dự đoán. Vùng đỏ đóng góp dương mạnh hơn cho lớp đó. Đây không phải đường viền vùng bệnh.
- Chỉ dùng ảnh cam hoặc lựu. Mô hình luôn chọn một trong 9 lớp. Điểm softmax không bảo đảm kết quả chính xác. Ứng dụng không chủ động lưu ảnh người dùng vào thư mục dự án.

## 5. Khắc phục sự cố

- Không nhận lệnh py → kiểm tra Python Launcher hoặc chạy python --version, nếu đúng 3.12 thì thay py -3.12 bằng python trong phần 2.
- Thiếu tensorflow → kiểm tra đúng môi trường .venv và chạy lại lệnh cài requirements.txt. Nếu lỗi DLL trên Windows, kiểm tra Microsoft Visual C++ Redistributable x64.
- Cổng 5050 đang bận → dừng phiên FruitLens đang mở trước khi chạy lại.
- Ảnh HEIC → xuất thành JPG hoặc PNG, tối đa 10 MB và 25 triệu pixel.

## 6. Deploy bằng Vercel

Repo đã có `vercel.json` để Vercel chạy Flask app trong `app.py`.

1. Đẩy toàn bộ dự án lên GitHub:

~~~powershell
git add .
git add -f model/best_model.keras static/cam.jpg static/luu.jpg
git commit -m "Prepare FruitLens for Vercel"
git push
~~~

2. Mở https://vercel.com/new và import kho GitHub.
3. Chọn **Import Project** rồi cấu hình:
   - Framework Preset: `Other`
   - Root Directory: `FruitLens`
   - Build Command: để trống
   - Output Directory: để trống
4. Nhấn **Deploy**.

Sau khi deploy, Vercel cung cấp địa chỉ dạng `https://ten-du-an.vercel.app`. Trang chủ và API `/predict` được phục vụ cùng ứng dụng.

TensorFlow làm gói triển khai nặng và có thể khởi động chậm. Nếu Vercel báo vượt giới hạn gói hoặc hết thời gian boot, hãy deploy frontend tại Vercel và phần Flask/TensorFlow tại Render hoặc Railway. Giữ `Root Directory` là `FruitLens` vì `app.py`, `requirements.txt` và `model/` nằm trong thư mục đó.

Nếu URL đang trả 404 ở cả trang chủ và `/predict`, kiểm tra lại phần **Settings → Root Directory**:

- Nếu Root Directory là `FruitLens`: Vercel dùng `FruitLens/vercel.json` và `FruitLens/api/index.py`.
- Nếu để Root Directory trống: Vercel dùng `vercel.json` ở thư mục gốc và `api/index.py`.

Không điền cả hai cấu hình; chọn đúng một tùy theo Root Directory. Sau khi đổi setting, mở **Deployments**, chọn deployment mới nhất rồi nhấn **Redeploy**.
