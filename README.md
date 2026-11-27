# Boox Poke 3 Dashboard: Lịch + Việc cần làm trên e-ink

Biến Boox Poke 3 thành màn hình để bàn, hiện:

- **lịch Google** hôm nay và ngày mai,
- **việc cần làm** (Google Tasks),
- **thời tiết + chất lượng không khí**,
- (tuỳ chọn) **mức dùng Claude**.

Ảnh tự cập nhật khoảng 15 phút/lần. **Chi phí: 0 đồng** (Google + GitHub miễn
phí). Không cần root hay jailbreak.

```text
Google Calendar + Tasks --> Apps Script --> GitHub Actions vẽ dashboard.png
                                                   |
                                             GitHub Pages
                                                   |
        Boox Poke 3: trình duyệt mở trang --> tự tải lại ảnh mỗi 15 phút
```

## 1. Thông số máy và cách thiết kế

```text
+-------------------+--------------------------------------------------------+
| Hạng mục          | Giá trị                                                |
+-------------------+--------------------------------------------------------+
| Máy               | Boox Poke 3, 6", Android 10 (Boox OS)                  |
| Màn hình          | 1448 x 1072, 300 PPI; dựng dọc = 1072 x 1448           |
| Ảnh dashboard     | 1072 x 1448, xám 8 bit (khớp 1:1, không bị co giãn)    |
| Cỡ chữ mặc định   | DASH_SCALE = 1.15                                      |
| Cách hiển thị     | Trình duyệt mở page/index.html (tự làm mới, chống      |
|                   | tắt màn hình bằng Wake Lock nếu trình duyệt hỗ trợ)    |
| Ban đêm           | Trang tải lại ảnh 60 phút/lần (0h-8h) để đỡ tốn pin    |
+-------------------+--------------------------------------------------------+
```

Nguồn thông số:
[Liliputing](https://liliputing.com/2020/10/190-onyx-boox-poke3-is-an-android-10-ereader-with-usb-c.html),
[B&H](https://www.bhphotovideo.com/c/product/1643734-REG/boox_opc0766r_onyx_boox_6_poke3.html).

## 2. Cấu trúc thư mục

```text
boox-dashboard/
+-- apps_script.gs              Lấy lịch + việc cần làm (dán vào Apps Script)
+-- render.py                   Vẽ ảnh 1072 x 1448 (Pillow)
+-- lunar.py                    Âm lịch
+-- sample.json                 Dữ liệu mẫu để thử vẽ
+-- setup_github.sh             Tạo repo GitHub và cài đặt 1 lệnh
+-- page/index.html             Trang cho Poke 3 (tự tải lại ảnh)
+-- tests/test_render.py        Smoke test
+-- mac/                        Tuỳ chọn: gửi mức dùng Claude lên dashboard
+-- .github/workflows/update.yml  GitHub tự vẽ + đăng ảnh theo lịch
```

## 3. Cài đặt (khoảng 30 phút)

Cần: tài khoản Google, tài khoản GitHub, một máy Mac để chạy lệnh (cài
`brew install gh git`), và Poke 3 có Wi-Fi.

### 3.1 Lấy dữ liệu Google bằng Apps Script

1. Mở [script.google.com](https://script.google.com) (đúng tài khoản Google
   có lịch) > **New project**, đặt tên `Boox Dashboard`.
2. Mở `apps_script.gs`, copy hết, dán vào Apps Script (xoá code mẫu).
3. Đổi dòng `const TOKEN = 'DOI-THANH-CHUOI-BI-MAT';` thành một chuỗi bí mật
   của sếp (chữ và số, 10-20 ký tự). **Save**.
4. Cột trái **Services** > **+** > **Google Tasks API** > **Add**.
5. Chọn hàm `testCollect` > **Run** > cấp quyền. Google báo "hasn't verified
   this app": **Advanced > Go to ... (unsafe) > Allow** (script của chính sếp).
6. **Deploy > New deployment** > bánh răng > **Web app**: Execute as **Me**,
   Who has access **Anyone** > **Deploy** > copy **Web app URL**. 
7. Ghép `DATA_URL` = `<Web app URL>?token=<chuỗi bí mật>`. Dán thử vào trình
   duyệt, thấy JSON có tên sự kiện là đúng.

Sửa code Apps Script sau này: **Deploy > Manage deployments > bút chì >
Version: New version > Deploy** (link giữ nguyên).

### 3.2 Tạo repo GitHub

```sh
cd boox-dashboard
bash setup_github.sh
```

Script hỏi: đăng nhập GitHub, tên repo (Enter = `boox-dashboard`), toạ độ
thành phố cho thời tiết (Google Maps, chuột phải vào thành phố), `DATA_URL`
(chữ không hiện khi dán). Xong script in ra link trang cho Poke 3:

```text
https://<tên-github>.github.io/<tên-repo>/<SECRET_PATH>/
```

Lưu ý: script tự `git init` bên trong thư mục `boox-dashboard` và đẩy lên repo
mới của sếp trên GitHub. Chỉ chạy khi sếp thật sự muốn đưa lên GitHub.

### 3.3 Mở trên Poke 3

1. Bật Wi-Fi, mở trình duyệt (Chrome hoặc trình duyệt Boox).
2. Vào link ở bước 3.2. Thấy ảnh dashboard là xong (lần đầu chờ 1-2 phút nếu
   chưa thấy).
3. **Chạm vào màn hình**: trang vào toàn màn hình và tải ảnh mới ngay.
4. Đặt trang làm trang chủ hoặc bookmark để mở lại nhanh.

## 4. Cài đặt Poke 3 để chạy cả ngày

```text
+----+---------------------------------------------------------------------+
| No | Cài đặt (tên menu có thể khác theo phiên bản firmware)               |
+----+---------------------------------------------------------------------+
| 1  | Wi-Fi: luôn bật khi màn hình sáng                                    |
| 2  | Tự tắt màn hình (Screen timeout): đặt Never hoặc mức tối đa          |
| 3  | Xoay màn hình: khoá chiều dọc                                        |
| 4  | Tối ưu ứng dụng (App Optimization) cho trình duyệt: chọn Regal hoặc  |
|    | Normal; nếu bị bóng mờ thì bấm làm mới toàn màn hình trên thanh Boox |
| 5  | Pin: không giới hạn nền cho trình duyệt                              |
| 6  | Cắm sạc khi để bàn (khuyến nghị)                                     |
+----+---------------------------------------------------------------------+
```

Poke 3 không tự ngủ sâu rồi thức dậy theo giờ, nên pin tụt nhanh hơn một
chiếc máy chỉ đọc sách. Nếu màn hình tắt thì trang dừng; mở lại là ảnh mới tự
tải.

## 5. Tuỳ chỉnh

```text
+-----------------------------+----------------------------------------------+
| Muốn                        | Sửa gì                                       |
+-----------------------------+----------------------------------------------+
| Cập nhật ngay, không chờ    | GitHub > Actions > Cập nhật dashboard Boox   |
|                             | Poke 3 > Run workflow, rồi chạm màn hình     |
| Đổi thành phố thời tiết     | DASH_LAT, DASH_LON trong update.yml          |
| Chữ to/nhỏ hơn              | Variables: DASH_SCALE (mặc định 1.15; nhỏ    |
|                             | hơn = hiện nhiều việc hơn)                   |
| Ẩn bớt lịch                 | Variables: DASH_SKIP_CALENDARS = tên lịch,   |
|                             | cách nhau dấu phẩy                           |
| Đổi tần suất tải lại ảnh    | DAY_REFRESH_MIN / NIGHT_REFRESH_MIN trong    |
|                             | page/index.html                              |
| Giảm bóng mờ                | FULL_RELOAD_EVERY (ví dụ 4) trong cùng file  |
+-----------------------------+----------------------------------------------+
```

Sửa `page/index.html` rồi push lên repo thì workflow tự đăng lại. Ảnh trên
GitHub chỉ đổi theo lịch workflow (15 phút/lần ban ngày, 4 tiếng/lần ban đêm,
GitHub có thể chạy trễ 10-30 phút); trang trên Poke 3 chỉ tải lại ảnh đó.

## 6. Tuỳ chọn: hiện mức dùng Claude

Cần gói Claude Pro/Max và một Mac luôn bật. Thư mục `mac/` đọc mức dùng 10
phút/lần, gửi lên Apps Script; đặt Variable `DASH_LAYOUT` = `claude` để dùng
bố cục Claude (đặt lại `lich` để về bố cục lịch).

> Dùng một địa chỉ nội bộ chưa công bố của Claude, có thể ngừng hoạt động bất
> cứ lúc nào. Coi như tính năng cho vui. File cấu hình trên Mac vẫn tên
> `~/.kindle-dashboard-url` (giữ nguyên để không phá `install.sh`).

Các bước chi tiết giống Phần 5 trong `../reference/huong-dan-kindle-dashboard.md`.

## 7. Kiểm thử

```sh
source /Users/ThaiNguyen/Python/.venv/bin/activate
python -m unittest discover -s tests -v
```

Smoke test kiểm tra: ảnh ra đúng 1072 x 1448 và không trắng trơn, đổi kích
thước bằng biến môi trường hoạt động, trang trỏ đúng ảnh, workflow đăng trang
cạnh ảnh. Xem thử ảnh mẫu:

```sh
python render.py --sample sample.json --now "2026-11-06T10:30" --out /tmp/preview.png
```

Máy cục bộ chưa có font Inter nên chữ tiếng Việt trong ảnh thử có thể vỡ dấu;
trên GitHub workflow tự tải font nên không bị.

## 8. Xử lý sự cố

```text
+---------------------------------+-----------------------------------------+
| Hiện tượng                      | Cách sửa                                |
+---------------------------------+-----------------------------------------+
| Màn hình trắng, không có ảnh    | Mở link .../dashboard.png; kiểm tra     |
|                                 | Wi-Fi và workflow đã chạy xong chưa.    |
| Link báo 404                    | Chưa bật Settings > Pages > Source:     |
|                                 | GitHub Actions, workflow chưa xong,     |
|                                 | hoặc SECRET_PATH sai.                   |
| Actions lỗi "kiểm tra token"    | DATA_URL sai token: dán DATA_URL vào    |
|                                 | trình duyệt, ra {"error":"forbidden"}   |
|                                 | là sai. Sửa secret DATA_URL.            |
| Actions lỗi ở bước tải font     | Lỗi mạng thoáng qua, Re-run jobs.       |
| Ảnh cũ                          | GitHub chạy trễ là bình thường. Run     |
|                                 | workflow tay, rồi chạm màn hình.        |
| Bóng mờ                         | Giảm FULL_RELOAD_EVERY hoặc làm mới     |
|                                 | toàn màn hình thủ công.                 |
| Pin tụt nhanh                   | Tăng DAY_REFRESH_MIN (ví dụ 30), cắm    |
|                                 | sạc khi để bàn.                         |
+---------------------------------+-----------------------------------------+
```

## 9. Bảo mật

1. **Không gửi `DATA_URL`, `TOKEN` hay link trang cho ai.** Lỡ lộ thì đổi
   `TOKEN` trong Apps Script (Deploy > New version) và cập nhật secret
   `DATA_URL` trên GitHub.
2. Repo là **công khai**: không dán token thật vào `apps_script.gs`. Token chỉ
   nằm trong Apps Script và trong GitHub Secrets. Đường dẫn ảnh được giấu bằng
   `SECRET_PATH` (secret ngẫu nhiên 12 ký tự); trang có `noindex`.
3. Ai có link trang là xem được lịch của sếp, giống một link chia sẻ.

## 10. Giới hạn đã biết

- Chưa thử trên Poke 3 thật, chưa đo pin, chưa chạy workflow trên GitHub: sẽ
  cập nhật sau khi sếp chạy thử.
- Tên menu cài đặt Boox thay đổi theo firmware nên mục 4 chỉ là hướng dẫn chung.
- Wake Lock phụ thuộc trình duyệt; nếu không hỗ trợ, phải đặt Screen timeout
  thủ công (mục 4, dòng 2).
- Tên file `~/.kindle-dashboard-url` và job `com.kindledashboard.claude-usage`
  trong `mac/` giữ tên cũ.

---

Phần vẽ ảnh dựa trên bộ Kindle Dashboard gốc (xem `../reference/`). Thời tiết:
Open-Meteo. Font Inter (SIL Open Font License), tự tải khi chạy.
