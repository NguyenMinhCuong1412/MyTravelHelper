# MyTravelHelper

Nhập đánh giá hoặc yêu cầu du lịch bằng tiếng Anh. Giao diện tiếng Việt. Tất cả dự đoán chạy bằng PyTorch CPU trên máy đang chạy ứng dụng. Lần đầu cần internet để tải khoảng 860 MB trọng số. Dự trù 3–4 GB đĩa trống cho môi trường và cache.

| File | Vai trò |
|---|---|
| MyTravelHelper.ipynb | 6 yêu cầu cơ bản và 4 yêu cầu nâng cao, mỗi yêu cầu một cell |
| app.py | Giao diện Streamlit |
| analysis_nlp.py | Ba pipeline, tách khía cạnh và nhận diện thời gian |
| requirements.txt | Các gói để chạy ứng dụng trên Windows x64 hoặc Linux x64 |

## Chạy trên Windows

1. Giải nén ZIP. Trong File Explorer, mở thư mục chứa `app.py`. Gõ `powershell` vào thanh địa chỉ rồi nhấn Enter.
2. Chạy `py -3.12 --version`. Nếu chưa có Python 3.12, cài bản Windows x64 từ python.org, chọn thêm Python Launcher rồi mở lại PowerShell.
3. Chạy lần lượt từng dòng bên dưới. Dùng trực tiếp Python của môi trường ảo để tránh lỗi chính sách kích hoạt PowerShell.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

4. Mở địa chỉ Local URL trong terminal. Chọn **Đánh giá chuyến đi**, giữ ví dụ và bấm **Phân tích**. Kiểm tra bốn khía cạnh. Chọn **Yêu cầu du lịch**, chạy ví dụ rồi kiểm tra Paris và next Friday. Nhấn Ctrl+C trong terminal để dừng.
5. Để chạy notebook trong cùng thư mục, dùng các lệnh dưới. Trong JupyterLab, mở notebook, chọn kernel **MyTravelHelper** rồi chọn **Run → Run All Cells**. Cell tìm model cần internet. Những cell suy luận có thể chạy từ cache sau lần tải đầu tiên.

```powershell
.\.venv\Scripts\python.exe -m pip install jupyterlab ipykernel
.\.venv\Scripts\python.exe -m ipykernel install --user --name mytravelhelper --display-name MyTravelHelper
.\.venv\Scripts\python.exe -m jupyterlab
```

## Đưa lên Streamlit Community Cloud và hoàn tất cell 10

1. Đăng nhập GitHub, chọn **New repository**, đặt tên **mytravelhelper**, chọn quyền truy cập phù hợp rồi **Create repository**.
2. Chọn **uploading an existing file** (hoặc **Add file → Upload files**). Tải các file đã giải nén trong bảng trên và README lên ngay ở gốc repository. Chọn **Commit changes**. Mở repo để kiểm tra nhìn thấy ngay app.py và requirements.txt. Không đưa ZIP, .venv hoặc cache mô hình vào repo.
3. Đăng nhập https://share.streamlit.io bằng tài khoản của mình, kết nối GitHub và cấp quyền cho repository vừa tạo.
4. Chọn **Create app → Deploy a public app from GitHub** hoặc tùy chọn triển khai từ repo có sẵn. Chọn repo, nhánh chứa code (thường là main), main file path là **app.py**, trong **Advanced settings** chọn Python **3.12**. Bấm **Deploy**. Nếu repo riêng tư, cấp quyền đọc đúng repo trong phần kết nối GitHub.
5. Đợi trang MyTravelHelper hiện ra. Chạy cả hai ví dụ như bước 4 ở trên. Nếu build lỗi, mở **Manage app → Logs**, kiểm tra đúng phiên bản Python, đường dẫn file và phiên bản torch có hậu tố +cpu. Lần đầu phân tích cần thời gian tải trọng số.
6. Sao chép URL ứng dụng có đuôi .streamlit.app. Mở bằng cửa sổ riêng tư để kiểm tra quyền của người chấm. Mở notebook, nhấp đúp cell 10, thay dòng trạng thái bằng liên kết Markdown đến URL thực, nhấn Shift+Enter rồi Ctrl+S. Cập nhật notebook trong repo và ZIP nộp bài.
