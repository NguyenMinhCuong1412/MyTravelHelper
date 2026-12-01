# MyTravelHelper

MyTravelHelper phân tích đánh giá chuyến đi và yêu cầu du lịch bằng tiếng Anh qua giao diện Streamlit tiếng Việt. Ứng dụng dùng các mô hình Hugging Face chạy bằng PyTorch CPU.

**Ứng dụng trực tuyến**  
[https://mytravelapper-nguyenminhcuong-25127286.streamlit.app](https://mytravelapper-nguyenminhcuong-25127286.streamlit.app)

**Repository GitHub**  
[https://github.com/NguyenMinhCuong1412/MyTravelHelper](https://github.com/NguyenMinhCuong1412/MyTravelHelper)

## Chức năng

- Phân loại cảm xúc chung của đánh giá thành tích cực, trung tính hoặc tiêu cực.
- Phân tích cảm xúc theo khía cạnh giá cả, dịch vụ, phòng và đồ ăn.
- Phát hiện các chủ đề được nhắc đến trong đánh giá.
- Phân loại ý định trong yêu cầu du lịch.
- Nhận diện địa danh bằng mô hình NER và cụm thời gian bằng quy tắc.

Ứng dụng minh họa bằng văn bản tiếng Anh. Các mô hình và bộ quy tắc hiện tại được chọn cho tiếng Anh.

## Kiến trúc và mô hình

|Chức năng|Mô hình hoặc phương pháp|
|---|---|
|Cảm xúc chung và theo khía cạnh|`cardiffnlp/twitter-roberta-base-sentiment-latest`|
|Ý định và phát hiện chủ đề|`typeform/mobilebert-uncased-mnli`|
|Địa danh|`dslim/distilbert-NER`|
|Cụm thời gian|Quy tắc biểu thức chính quy trong `analysis_nlp.py`|

Giao diện nằm trong `app.py`. Các pipeline và hàm phân tích nằm trong `analysis_nlp.py`. Notebook mô tả yêu cầu, kiến trúc, lựa chọn mô hình, kiểm thử và triển khai.

## Cấu trúc file

|File|Nội dung|
|---|---|
|`MyTravelHelper.ipynb`|Notebook gồm 6 yêu cầu cơ bản và 4 yêu cầu nâng cao, mỗi yêu cầu nằm trong một cell riêng|
|`app.py`|Giao diện Streamlit|
|`analysis_nlp.py`|Tải mô hình, phân tích cảm xúc, khía cạnh, chủ đề, ý định và thực thể|
|`requirements.txt`|Các thư viện cần thiết để chạy ứng dụng|
|`README.md`|Hướng dẫn sử dụng và thông tin triển khai|

## Chạy ứng dụng trên Windows

Cần Python 3.12 và kết nối Internet cho lần đầu cài thư viện, tải mô hình. Các mô hình có tổng dung lượng khoảng 860 MB. Nên để trống khoảng 3–4 GB cho môi trường Python và cache.

Mở PowerShell tại thư mục có `app.py`, rồi chạy:

```
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Mở địa chỉ **Local URL** hiện trong PowerShell. Chọn **Đánh giá chuyến đi** hoặc **Yêu cầu du lịch**, nhập văn bản tiếng Anh rồi bấm **Phân tích**. Giữ PowerShell mở trong lúc sử dụng ứng dụng. Nhấn `Ctrl+C` trong PowerShell để dừng.

## Chạy notebook

Trong PowerShell tại thư mục dự án, cài và khởi động JupyterLab:

```
.\.venv\Scripts\python.exe -m pip install jupyterlab ipykernel
.\.venv\Scripts\python.exe -m ipykernel install --user --name mytravelhelper --display-name MyTravelHelper
.\.venv\Scripts\python.exe -m jupyterlab
```

Trong JupyterLab, mở `MyTravelHelper.ipynb`, chọn kernel **MyTravelHelper**, rồi chọn **Run → Run All Cells**. Cell tìm mô hình cần kết nối Internet. Sau khi mô hình đã tải, các cell suy luận có thể dùng lại cache.

## Kiểm thử và triển khai

Notebook đã chạy các bước tải mô hình, tìm kiếm mô hình trên Hugging Face Hub, kiểm tra từng pipeline, thử giao diện ở hai chế độ, kiểm tra ô nhập rỗng, phân tích cảm xúc theo khía cạnh, phân loại ý định, trích xuất thực thể và phát hiện chủ đề.

Ứng dụng đã được triển khai trên Streamlit Community Cloud. URL triển khai được ghi tại cell 10 của notebook. Khi cập nhật mã nguồn trên GitHub, Streamlit Community Cloud sẽ lấy phiên bản mới từ repository.

## File nộp bài

Nộp notebook `MyTravelHelper.ipynb`, các file Python `app.py` và `analysis_nlp.py`, cùng `requirements.txt`. Không đưa thư mục `.venv`, cache mô hình hoặc file mô hình tải về vào bộ nộp.