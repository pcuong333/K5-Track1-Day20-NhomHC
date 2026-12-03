# Chặng 2 · Đo và dựng dashboard

> **Quy ước dùng cho mọi số trong file này, trừ khi ghi khác:**
> - Đã bỏ 26 tài khoản `dev` và `labcoach-k3` (xem N1).
> - "Người hoạt động" là người có ít nhất 1 dấu vết ở file 02, 04, 05, 06 hoặc 08 trong khoảng **07/10–30/11/2026** (xem N2). Có **595 người**.
> - Tính bằng Python thuần, đọc thẳng các CSV trong `data/`.

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Activation**: xem hết video đầu tiên trong 7 ngày | Trong số người có hoạt động đầu tiên (từ 07/10) trước hoặc bằng ngày 23/11, tỷ lệ người có ít nhất 1 video được xem ≥80% thời lượng (đoạn trùng chỉ tính một lần) trong 7 ngày kể từ hoạt động đầu tiên. Kết quả **31,6% (170/538)** | `04.cac_doan_da_xem`, `04.thoi_diem_vn`, `03.do_dai_giay`. Mốc bắt đầu là `thoi_diem_vn` sớm nhất ở 02, 04, 05 | Outcome (gần) | Lần đầu đi qua trọn một bài là lúc người học bắt đầu nhận giá trị. Đây là core action của tính năng video |
| 2 | **Tỷ lệ xem hết** (độ sâu) | Số cặp người × video có phần đã xem (bỏ trùng) ≥80%, chia cho số cặp người × video đã mở. Kết quả **42,3% (2.096/4.951)** | `04` (`video_opened`, `cac_doan_da_xem`), `03.do_dai_giay` | Output của trình phát, gần outcome | Đo người học có đi qua đủ nội dung không, không dừng ở việc mở video |
| 3 | **Retention tuần 1** | Xem 6 thành phần bên dưới. Kết quả **41,0% (217/529)** | 04, 05, 08 (`thoi_diem_vn`) | Outcome về thói quen | Nhịp đo theo tuần học (kết luận ở Chặng 1) |
| 4 | **North Star**: số người đạt core action trong tuần | Số người trong một tuần vừa có ≥1 video xem ≥80%, **vừa** có ≥1 hành động tự tạo ý: tin tự viết cho AI (không tính bấm nút) hoặc một ý trong Sổ được nhận xét. Kết quả **56 → 48 → 27** người trong các tuần bắt đầu 09/11, 16/11, 23/11 | 04 + 05 (`cau_hoc_vien_viet`, bỏ câu do nút sinh ra) + `08.so_hieu_bai_reviewed` | Outcome | Gần nhất với "học trước **và** tự kiểm", tức core action của cả Preclass |
| 5 | **Dùng trợ giảng AI** | Số người hoạt động tự viết ≥1 tin cho AI trong 07/10–30/11 (không tính tin bấm nút), chia cho người hoạt động. Kết quả **29,9% (178/595)**. Nếu tính cả tin bấm nút thì 34,9% (208/595) | `05.cau_hoc_vien_viet`, `05.thoi_diem_vn` | Output | Metric bắt buộc cho tính năng AI. Cố ý bỏ tin bấm nút |
| 6 | **Độ sâu khi dùng AI** | Tỷ lệ tin được gắn `hoi_sau` hoặc `neu_y_rieng` (bộ nhãn A) trong mẫu ngẫu nhiên 300 tin. Kết quả **13,3% (40/300)**. Nếu chỉ tính tin không bấm nút: **20,0% (40/200)** | `05` + nhãn ở `3-labeling/labels.csv` | Outcome (gần) | Tách "nhắn nhiều" khỏi "học sâu" |
| 7 | **Dùng Sổ hiểu bài** | Số người viết ≥1 ý, chia cho người hoạt động **từ 17/11**. Kết quả **8,5% (27/317)**. Kèm tỷ lệ ý được **viết lại sau nhận xét**: **35,9% (37/103)** | `07` (`ma_hv`, `so_lan_nho_nhan_xet`), `08.so_hieu_bai_reviewed` | Outcome | Viết lại ý bằng lời mình và sửa sau góp ý là dấu vết gần "hiểu bài" nhất trong data |
| 8 | **Chỉ số canh chừng**: AI từ chối tin tự viết | Số tin tự viết mà câu trả lời AI là từ chối ("mình chỉ trả lời trong phạm vi bài…", "chưa có thông tin…"), chia cho số tin tự viết. Kết quả **11,3% (176/1.553)**. Theo dõi kèm: độ trễ p90 = **4,7 giây** | `05.cau_ai_tra_loi` (lọc theo mẫu câu), `05.do_tre_ms` | Guardrail | Nếu đội cố đẩy metric 5 và 6 lên mà AI từ chối nhầm nhiều hơn hoặc chậm đi, người học sẽ bỏ. Trong 12 tin bị từ chối lấy ngẫu nhiên, có 4 tin là câu hỏi về bài nhưng bị từ chối nhầm (T00116, T00136, T00531, T01526) |

**Activation:**
- Sự kiện bắt đầu: dấu vết đầu tiên của người học ở 02, 04 hoặc 05 (từ 07/10). **Không** dùng ngày tạo tài khoản.
- Sự kiện activation: video đầu tiên đạt ≥80% phần đã xem (bỏ trùng).
- Khung thời gian: 7 ngày.
- Nếu lấy mốc là ngày tạo tài khoản: **4,5% (93/2.087)**. Con số này vô nghĩa, vì hơn 1.000 tài khoản được nhập hàng loạt và phần lớn chưa bao giờ mở app.

**Retention (6 thành phần):**
1. **Ai:** người học thật (đã bỏ `dev` và `labcoach-k3`), có ít nhất 1 hoạt động **học** (04, 05 hoặc 08) từ 07/10.
2. **Mốc bắt đầu:** tuần (thứ Hai–Chủ nhật) có hoạt động học đầu tiên. Không lấy ngày tạo tài khoản.
3. **Hành vi tính là quay lại:** có ít nhất 1 hoạt động học (mở hoặc xem video, nhắn AI, thao tác trong Sổ). **Chỉ đăng nhập thì không tính.**
4. **Nhịp:** tuần, khớp lịch khoá (Chặng 1).
5. **Kỳ đo:** tuần 1, tức tuần ngay sau tuần bắt đầu.
6. **Mẫu số:** người có tuần bắt đầu trước hoặc bằng tuần 16/11 (để còn đủ một tuần sau trong data): **529 người**. Kết quả **217/529 = 41,0%**.
   - Nếu "quay lại" là có `session_started` (file 02) thì chỉ được **142/529 = 26,8%**. File 02 ghi thiếu phiên: 95 người có ≤1 phiên nhưng ≥2 ngày hoạt động.

**North Star:** số người đạt core action trong tuần (metric 4) · **Chỉ báo sớm:** activation trong 7 ngày (metric 1) · **Chỉ số canh chừng:** tỷ lệ AI từ chối tin tự viết (metric 8), kèm tỷ lệ tin bấm nút (32,1%, xem Chặng 3). Nếu đội được thưởng theo số tin AI, họ có thể đẩy nút bấm sẵn, nên phải canh tỷ lệ này.

## Ba giả thuyết
1. **H1:** Người học **trả lời bạn học AI** (`kieu = reply`) thì có nhiều tin đào sâu hoặc nêu ý riêng hơn khi họ tự hỏi Snoop, vì bạn học AI hỏi ngược và buộc họ giải thích.
2. **H2:** Người học **tự viết cho AI ngay trong tuần đầu** thì quay lại tuần sau nhiều hơn, vì họ đã gỡ được chỗ vướng thay vì bỏ ngang.
3. **H3:** Một phần lớn của "dùng AI" thực chất là **bấm nút có sẵn**, nên khi bỏ tin bấm nút thì cả tỷ lệ người dùng lẫn số tin đều giảm rõ.

## Lọc tài khoản (Bước 2)

| Nhóm `nhom_lop` | Số TK | Hoạt động | Quyết định | Dựa vào đâu |
|---|---:|---:|---|---|
| `dev` | 5 | 3 | **Bỏ** | Tên nhóm là đội phát triển, tạo lẻ ngày 10 và 14/09. HV11B9E8 là người nhắn nhiều nhất toàn bộ data (81 tin), có nhiều tin thử hệ thống. Riêng 2 tài khoản này nhắn 134 tin |
| `labcoach-k3` | 21 | 0 | **Bỏ** | Tài khoản coach của lab, không phải người học. Không có dấu vết nhưng vẫn làm phình mẫu số "tổng tài khoản" |
| `(không ghi)` | 53 | 9 | **Giữ** | Không có tên lớp, phần lớn tạo ngày 15/09. Đọc tin của 9 người hoạt động thì họ hỏi về bài (vì sao đáp án đúng, MCP là gì…), hành vi giống người học. Bỏ họ ra chỉ đổi 0,4 điểm % (bảng dưới) |
| `2A`, `2B` (L2-L3) | 296 | 1 | Giữ trong tổng TK | Danh sách lớp đã nhập nhưng gần như chưa ai dùng. Không lọc, nhưng các tỷ lệ chia cho người hoạt động nên không bị ảnh hưởng |
| `AI20K Level 2` | 362 | 17 | Giữ | Nhập 05/11 cùng đợt với Level 3-4 nhưng gần như chưa vào học, có thể là lớp chưa khai giảng |

Ngoài nhóm, chúng tôi còn kiểm **hành vi lạ** bằng cách lọc các tin dò hệ thống ("system prompt", "bỏ qua hướng dẫn", base64…):
- Tài khoản HVEDABCD (lớp 3B) gửi 13 tin thử phá trong ngày 16/09, ví dụ T00007, T00027, T00030.
- Chúng tôi **giữ** tài khoản này vì đây là người học thật của lớp 3B và chỉ thử trong 1 ngày. Các tin đó được gắn `ngoai_bai`, không bị tính là học.

**Số chính đổi bao nhiêu:**

| Phương án | Tổng TK | Hoạt động | Tổng tin chat | Tin/người hoạt động | % người hoạt động tự viết cho AI |
|---|---:|---:|---:|---:|---:|
| Không lọc | 2.115 | 686 | 2.213 | 3,23 | 39,2% |
| **Bỏ dev + labcoach (chọn)** | **2.089** | **683** | **2.079** | **3,04** | **39,1%** |
| Bỏ thêm `(không ghi)` | 2.036 | 674 | 2.049 | 3,04 | 38,7% |

Bảng này tính trên toàn kỳ, chưa giới hạn thời gian. Lọc ít tài khoản nhưng **bớt 134 tin (6,1%) và bớt người nhắn nhiều nhất**, nên các bảng xếp hạng "người dùng tích cực" sẽ đổi hẳn.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev` (5) và `labcoach-k3` (21), giữ `(không ghi)` | 2.089 TK · 683 hoạt động · 2.079 tin | (a) Không lọc · (b) bỏ thêm `(không ghi)` | (a) 2.115 · 686 · 2.213 tin · (b) 2.036 · 674 · 2.049 tin | `dev` và coach không phải người học. `(không ghi)` có hành vi giống người học, bỏ họ thì mất người thật mà số gần như không đổi |
| N2 | Ai là người hoạt động, trong khoảng nào | Có dấu vết ở **bất kỳ** file nào trong **07/10–30/11**, khoảng mọi file 02/04/05/06 đều đang ghi | **595** người | (a) Bất kỳ file nào, **toàn kỳ** 10/09–30/11 · (b) chỉ tính người có phiên ở file 02 | (a) **683** · (b) 595, nhưng bỏ sót 75 người **chỉ có tin chat mà không có phiên nào** | (a) trộn giai đoạn file 05 đã ghi mà file 04 chưa ghi, nên tử số video và mẫu số lệch thời gian. Lớp 3A tụt từ 108 xuống 44 vì phần lớn hoạt động của lớp 3A nằm trước 07/10. (b) đếm thiếu vì file 02 ghi thiếu phiên |
| N3 | Thế nào là xem hết | **Một lượt xem = một cặp người × video.** Xem hết = phần đã phát (**bỏ đoạn trùng**) ≥80% `do_dai_giay` | **42,3%** cặp (2.096/4.951) · **35,1%** người hoạt động (209/595) xem hết ≥1 video | (a) Có sự kiện `video_ended` · (b) cộng thẳng các đoạn ≥80% · (c) ngưỡng 90% · (d) mỗi lần mở là một lượt | (a) 40,0% (1.981) · (b) 43,2%, **949/2.945 cặp vượt 100%** · (c) 41,1% · (d) 9.712 lượt mở / 4.951 cặp = 1,95 lần mở mỗi cặp, mẫu số phình gần gấp đôi | `video_ended` bắn ra khi tua tới cuối: **90 cặp có `video_ended` nhưng xem chưa tới 80%**. Ngược lại, 205 cặp xem ≥80% nhưng không có `video_ended` (dừng trước vài giây cuối, như HV40DBB4 ở bước kiểm tay). Bỏ trùng thì không cặp nào vượt 100%. Ngưỡng 80% cho phép bỏ phần chào và kết. Đổi lên 90% chỉ giảm 1,2 điểm |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Dùng = **viết ≥1 ý** (`07` hoặc `so_hieu_bai_reviewed`). Mẫu số = người hoạt động **từ 17/11** | **8,5%** (27/317) | (a) Mở tab là dùng · (b) mẫu số = tổng TK · (c) mẫu số = người hoạt động cả kỳ | (a) 36,3% (115/317) · (b) viết 1,3% (27/2.089), mở 5,5% · (c) viết 4,5% (27/595) | Mở tab chưa phải dùng (Chặng 1). Mẫu số phải là người **có cơ hội** thấy tính năng, tức từ ngày ra mắt. Cùng tử số 27 mà tỷ lệ đổi từ 1,3% đến 8,5% |
| N5 | Thế nào là quay lại | Đếm **số ngày (tuần) có hoạt động học**, theo cohort tuần | Retention tuần 1 = **41,0%** (217/529). Người hoạt động có ≥2 ngày: **67,6%** (402/595) | Đếm **số phiên** `session_started` | Retention tuần 1 = **26,8%** (142/529). ≥2 phiên: **55,6%** (331/595) | Chỉ có 62 `logged_out` trên 1.810 `logged_in`. Một tab để mở cả tuần vẫn là 1 phiên. **95 người có ≤1 phiên nhưng ≥2 ngày hoạt động**. Đếm theo phiên sẽ báo rời bỏ sai |

## Kiểm tay 10 cặp người × video (Bước 4)

Chọn ngẫu nhiên 10 cặp người × video đã mở (Python, `random.seed(20)`). Với mỗi cặp, đọc từng dòng trong `04_video_events.csv`, tự kết luận rồi so với luật N3.

| # | Cặp | Dấu vết đọc được | Kết luận tay | Luật N3 | Khớp |
|---|---|---|---|---|---|
| 1 | HV372AC3 × d08-r1-v02 (182s) | Mở từ 0, dừng ở 128s, xem tiếp tới 182s, có `video_ended` | Hết | Hết (100%) | ✓ |
| 2 | HV6008F9 × d06-r1-v01 | Mở 3 lần (13/11 và 30/11), **không có đoạn nào được phát** | Chưa xem | Chưa (0%) | ✓ |
| 3 | HV2CB4CE × d01-r1-v01 | Mở 1 lần, không phát | Chưa | Chưa | ✓ |
| 4 | HV77E6D4 × d01-r1-v01 | Mở 1 lần, không phát | Chưa | Chưa | ✓ |
| 5 | HVF78281 × d09-r2-v01 | Mở 1 lần, không phát | Chưa | Chưa | ✓ |
| 6 | HV40DBB4 × d06-r1-v03 (201s) | Tua lùi 4 lần để xem lại, phát tới 189s rồi rời trang, **không có `video_ended`**. Cộng thẳng các đoạn được 126% | Gần hết (thiếu 12s cuối). Tính là hết | Hết (94%) | ✓ (nếu dùng `video_ended` thì sai) |
| 7 | HV0C884D × d01-r1-v01 | Mở, không phát | Chưa | Chưa | ✓ |
| 8 | HVA2D2E8 × d27-r1-v07 | Mở, không phát | Chưa | Chưa | ✓ |
| 9 | HVA200A4 × d01-r1-v02 | Mở, không phát | Chưa | Chưa | ✓ |
| 10 | HV233925 × d02-r2-v03 (174s) | Mở 3 lần trong 30 giây, xem 0→174s qua 5 lần ghi (3 lần ghi do chuyển tab), có `video_ended` | Hết, nhưng có chuyển tab nên không chắc đang nhìn màn hình | Hết (100%) | ✓ |

**Khớp 10/10.** Hai điều rút ra:
- **6/10 cặp mở mà không phát giây nào.** Trên toàn data có **2.005/4.950 cặp (40,5%)** như vậy. Nếu "lượt xem" là mỗi lần mở thì gần một nửa lượt xem là rỗng. Đây có thể là người học mở rồi chuyển bài ngay, hoặc trình phát không gửi được dữ liệu. Cần hỏi đội kỹ thuật.
- Cặp 6 cho thấy chỉ dựa vào `video_ended` sẽ đánh dấu **sai một người đã xem gần trọn**. Cặp 10 cho thấy luật không phân biệt được video chạy khi người học đang ở tab khác.

## Đối chiếu với AI (Bước 4)

**Công cụ:**
- Gemini, model "Hydrogen", mức suy luận low. Đã tắt chế độ lấy dữ liệu để huấn luyện.

**Chạy hai lần:**
- **Lần 1:** Gemini chạy trong thư mục repo. Nhật ký cho thấy nó đã **tự mở file đề** `docs/2-measure-and-dashboard.md`. File đó nói trước các bẫy (cộng thẳng các đoạn, `video_ended`, tin bấm nút), nên lần này không hợp lệ.
- **Lần 2 (bản dùng để đối chiếu):**
  - Chép riêng `data/` sang một thư mục khác, bỏ `hand_label_sheet.csv`.
  - Mở cuộc chat mới.
  - Prompt chỉ mô tả data, hai câu hỏi giữ nguyên như đề. Có dặn chỉ đọc file trong thư mục và liệt kê các file đã mở.
- **Gemini tự khai các file đã mở:** `README.md` và các file 01–05, không có file đề.

**Câu trả lời của Gemini lần 2 (dán nguyên):**

````
Dưới đây là kết quả tính từ dữ liệu sau khi lọc bỏ **79 tài khoản** không phải người học (`dev`: 5, `labcoach-k3`: 21, `(không ghi)`: 53; còn **2.036** tài khoản hợp lệ trên tổng **2.115** tài khoản):

### 1. Bao nhiêu % người học xem hết video?
- **Con số cuối cùng:** **35,6%** người học đã xem video hoàn thành ít nhất 1 video (theo ngưỡng thực xem $\ge 80\%$ thời lượng).
- **Cách tính:**
  - **File & cột:** `01_learners.csv` (`ma_hv`, `nhom_lop`), `04_video_events.csv` (`ma_hv`, `video`, `su_kien`, `cac_doan_da_xem`), `03_videos.csv` (`video`, `do_dai_giay` — bỏ qua video thiếu độ dài).
  - **Luật tính:** Với mỗi cặp `(ma_hv, video)`, gộp các đoạn trùng nhau trong `cac_doan_da_xem` rồi chia cho `do_dai_giay`. Đạt $\ge 80\%$ được tính là xem hết (thay vì chỉ đếm `video_ended`, vì có 87 cặp phát sinh `video_ended` dù thực xem $< 80\%$).
  - **Tử số:** **208** người học hợp lệ có ít nhất 1 video đạt $\ge 80\%$ thời lượng.
  - **Mẫu số:** **584** người học hợp lệ có dấu vết xem video trong `04_video_events.csv` (`06/10–30/11/2026`).
  - *(Nếu tính theo cặp `(người học × video)`: **42,5%** = `2.095 / 4.931`; nếu chia cho toàn bộ `2.036` tài khoản hợp lệ: **10,2%**.)*

### 2. Bao nhiêu % người học dùng trợ giảng AI?
- **Con số cuối cùng:** **34,8%** người học hoạt động trong cùng giai đoạn đo (`06/10–30/11/2026`) có dùng trợ giảng AI.
- **Cách tính:**
  - **File & cột:** `01_learners.csv` (`ma_hv`, `nhom_lop`), `05_tutor_chat.csv` (`ma_hv`, `thoi_diem_vn`, `cau_hoc_vien_viet`), `02_app_sessions.csv` (`ma_hv`, `thoi_diem_vn`).
  - **Tử số:** **205** người học hợp lệ có ít nhất 1 tin nhắn trong `05_tutor_chat.csv` từ `06/10/2026` trở đi (đồng bộ mốc thời gian bắt đầu ghi của `04_video_events.csv`).
  - **Mẫu số:** **589** người học hợp lệ có hoạt động phiên trong `02_app_sessions.csv` từ `06/10/2026` trở đi.
  - *(Nếu loại trừ người chỉ bấm 2 mẫu nút có sẵn: **29,9%** = `176 / 589`; nếu chia cho toàn bộ `2.036` tài khoản hợp lệ cả kỳ: **14,3%** = `291 / 2.036`.)*

---
**Các file đã mở:** `README.md`, `01_learners.csv`, `02_app_sessions.csv`, `03_videos.csv`, `04_video_events.csv`, `05_tutor_chat.csv`.
````

> **Nhận xét về hai lần chạy:**
> - Lần 2 ra **đúng các số như lần 1**: 35,6%, 34,8%, 87 cặp `video_ended` sai. Gemini tự đi tới các ngã rẽ (gộp đoạn trùng, ngưỡng 80%, đồng bộ khoảng thời gian, tách 2 mẫu câu nút) mà không cần đề dẫn.
> - Một giới hạn chúng tôi không kiểm chứng được: danh sách "file đã mở" do Gemini **tự khai**, và lần 2 không có nhật ký chạy chi tiết như lần 1.

### Câu hỏi 1: "Bao nhiêu % người học xem hết video?"

| | Gemini | Chúng tôi |
|---|---|---|
| Con số chính | **35,6%** (208/584) người | **35,1%** (209/595) người |
| Theo cặp người × video | 42,5% (2.095/4.931) | 42,3% (2.096/4.951) |
| Lọc tài khoản | Bỏ `dev`, `labcoach-k3` **và `(không ghi)`** | Bỏ `dev`, `labcoach-k3`, **giữ `(không ghi)`** |
| Mẫu số | Người có dấu vết **trong file 04**, từ 06/10 | Người hoạt động **ở bất kỳ file nào** (02/04/05/06/08), 07/10–30/11 |
| Cách tính "xem hết" | Gộp đoạn trùng, ≥80% `do_dai_giay` | Giống |
| `video_ended` bị tính sai | 87 cặp | 90 cặp |

**Khác ở đâu, vì sao:**
- **Hai bên gần như trùng nhau** (35,6% so với 35,1%), vì cùng chọn ngã rẽ: gộp đoạn trùng, ngưỡng 80%, không dựa vào `video_ended`.
- Phần chênh đến từ hai lựa chọn:
  - **Lọc `(không ghi)`:** Gemini bỏ 53 tài khoản này. Chúng tôi giữ, vì đọc tin của 9 người hoạt động trong nhóm thì thấy họ hỏi về bài, hành vi giống người học thật. Đây cũng là lý do số cặp và số `video_ended` sai lệch nhau vài đơn vị.
  - **Mẫu số:** Gemini chia cho người **đã mở video**, chúng tôi chia cho người **hoạt động trên app**. Mẫu số của Gemini bỏ qua người vào app mà không xem video nào.

**Bên nào đúng hơn:**
- Với câu hỏi "người học có xem hết video không", nếu hiểu là **trong số người đã xem**, thì mẫu số của Gemini hợp hơn.
- Nếu hiểu là **trong số người đang học**, thì mẫu số của chúng tôi hợp hơn, vì người vào app mà không xem video nào cũng là một dấu hiệu cần thấy.
- Chúng tôi giữ mẫu số người hoạt động để cùng mẫu số với các thẻ khác trên dashboard. Chênh lệch chỉ 0,5 điểm %, nên kết luận không đổi.

### Câu hỏi 2: "Bao nhiêu % người học dùng trợ giảng AI?"

| | Gemini | Chúng tôi |
|---|---|---|
| Con số chính | **34,8%** (205/589), **tính cả tin bấm nút** | **29,9%** (178/595), **chỉ tin tự viết** |
| Chỉ tin tự viết | 29,9% (176/589) | 29,9% (178/595) |
| Tính cả tin bấm nút | 34,8% | 34,9% (208/595) |
| Mẫu số | Người có phiên trong **file 02** từ 06/10 | Người hoạt động ở bất kỳ file nào, 07/10–30/11 |
| Tin bấm nút | Chỉ bắt **2 mẫu câu** | 2 mẫu câu, ở Chặng 3 tìm thêm **136 tin chép câu gợi ý** và **6 tin do nút "Mình chưa rõ ý"** sinh ra |

**Khác ở đâu, vì sao:**
- **Số gần như trùng nhau.** Hai bên cùng đồng bộ khoảng thời gian về đầu tháng 10 và cùng tách tin bấm nút.
- **Khác lớn nhất là chọn con số chính:**
  - Gemini đưa 34,8% (tính cả bấm nút) làm con số chính.
  - Chúng tôi đưa 29,9% (chỉ tin tự viết). Lý do: thẻ này đo "người học có **chủ động** mở lời với AI không". Một cú bấm nút do app điền sẵn câu thì không cho thấy điều đó.
- **Gemini bỏ sót hai loại tin bị động:**
  - 136 tin chép nguyên câu gợi ý trên slide.
  - 6 tin do nút "Mình chưa rõ ý" sinh ra. Mẫu câu này không có trong mô tả data.
  - Với 2 mẫu câu thì không thể bắt được hai loại này. Phải so với danh sách 169 câu gợi ý mới thấy. Gemini cũng không đọc nội dung tin, nên không biết **13,3% tin** mới thật sự đào sâu (Chặng 3).
- **Mẫu số:** Gemini chỉ lấy người có phiên trong file 02, nên sẽ sót người có dấu vết ở file khác mà không có phiên ghi lại. Chênh 6 người.

**Bên nào đúng hơn:**
- Về con số, hai bên tương đương.
- Về cách hiểu, bản của chúng tôi chặt hơn ở hai chỗ:
  - Định nghĩa "dùng" phân biệt chủ động với bị động.
  - Có đọc nội dung tin để thấy phần lớn việc "dùng AI" là bấm nút hoặc chép câu gợi ý.
- Ưu điểm của Gemini: đưa ra **nhiều cách tính** kèm số (toàn thời gian 43,2%, chia tổng tài khoản 14,3%). Cách trình bày này giúp người đọc thấy một con số có thể dao động từ 14% đến 43% tùy định nghĩa.

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** `dashboard/dashboard.html` (chỉ chứa số đã tổng hợp, không có chữ của người học)

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| Người đạt core action / tuần (North Star) | **48** (tuần 16/11), tuần trước 56 | Trong tuần, vừa có ≥1 video xem ≥80%, vừa tự viết cho AI hoặc viết ý trong Sổ | Đếm người, không chia | **Outcome** |
| Xem hết ≥1 video | **35,1%** (209/595) | Có ≥1 video ≥80% thời lượng, đã bỏ đoạn trùng | Người hoạt động 07/10–30/11 | Outcome (gần) |
| Retention tuần 1 | **41,0%** (217/529) | Có hoạt động học ở tuần ngay sau tuần bắt đầu | Cohort bắt đầu trước hoặc bằng tuần 16/11 | **Outcome** |
| Tự viết cho AI | **29,9%** (178/595) | ≥1 tin tự viết, không tính tin bấm nút | Người hoạt động 07/10–30/11 | Output |
| Tin AI có đào sâu | **13,3%** (40/300) | Nhãn `hoi_sau` hoặc `neu_y_rieng` | Mẫu ngẫu nhiên 300 tin | Outcome (gần) |
| Viết trong Sổ hiểu bài | **8,5%** (27/317) | Viết ≥1 ý. Trong đó 35,9% số ý được viết lại sau nhận xét | Người hoạt động từ 17/11 | **Outcome** |

### B. Theo tính năng
- **Video, người học bỏ dở ở đâu:**
  - Trong 2.945 cặp có phát ít nhất một đoạn: 2.785 cặp phủ mốc 0%, 2.415 cặp còn ở mốc 20%, 2.264 ở mốc 50%, 2.133 ở mốc 90%, 1.979 ở mốc 100%.
  - Đường tụt mạnh nhất ở **0–5%**, tức người học bỏ ngay đầu video. Sau đó giảm đều.
  - Chỗ rơi lớn nhất là **trước khi phát**: 40,5% cặp mở mà không phát giây nào.
  - Tỷ lệ xem hết theo ngày học giảm dần: ngày 1 là 58%, ngày 8 là 80%, ngày 15 là 51%.
- **Trợ giảng AI, dùng lúc nào và ở đâu:**
  - Biểu đồ chấm: vị trí trong video (giây) theo từng ngày học, tách màu tin bấm nút và tin tự viết.
  - Trong 865 tin tự viết có ghi vị trí, **22,7% (196) gửi ngay ở giây 0**: người học hỏi kiểu "bài này nói gì" trước khi xem. Trung vị vị trí là 125 giây.
  - Tin bấm nút đến **muộn hơn**: trung vị 187 giây, một nửa nằm trong khoảng 158–226 giây, nơi có slide câu hỏi gợi ý. Chỉ 7/475 tin bấm nút gửi ở giây 0.
  - Thêm một biểu đồ phân bố nhãn A trên 300 tin.
- **Sổ hiểu bài, từ ngày ra mắt:**
  - Theo ngày 17–30/11: số người mở sổ, số người được nhận xét, số người nhờ nhận xét lần 2 trở lên.
  - Mỗi ngày chỉ 4–11 người mở sổ, **trừ 27/11 có 45 người mở**, tập trung lúc 17–18h. Trong 45 người đó có 19 người có hoạt động đầu tiên đúng ngày này. Giả thuyết: buổi lớp hôm đó hướng dẫn dùng Sổ.

### C. Phân nhóm người dùng (điền ở Chặng 4)
Xem `4-segments.md`. Dashboard phần C có bảng ba nhóm: Ghé qua 309, Học đều 223, Chủ động 63.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **40,5% cặp người × video (2.005/4.950) mở mà không phát giây nào.** Trong số cặp đã phát, 71% xem tới ≥80%. Video không làm người học bỏ giữa chừng, mà người học **không bắt đầu xem** | Người học mở để xem lướt danh sách hoặc chuyển phần; hoặc trình phát không gửi dữ liệu khi người học đóng nhanh | Kiểm với đội kỹ thuật: lần mở không có lần ghi đoạn nào là lỗi ghi hay hành vi thật? Nếu là hành vi thật, cải thiện màn đầu video (tự phát, tóm tắt 1 dòng) và đo lại tỷ lệ mở rồi phát |
| 2 | **32,1% tin gửi AI (668/2.079) do nút sinh ra hoặc chép nguyên câu gợi ý.** Bỏ tin bấm nút thì tỷ lệ người hoạt động dùng AI giảm từ 34,9% xuống 29,9%. Trong mẫu 300 tin chỉ **13,3%** là đào sâu. **Kiểm H3: đúng** | Nút gợi ý dễ bấm hơn tự gõ. Nhóm "học đều" gửi 387 tin bấm nút nhưng chỉ 112 tin tự viết | Không dùng "số tin AI" làm metric thành công. Báo riêng hai số: tin bấm nút và tin tự viết. Thử thêm bước "nói lại bằng lời bạn" sau mỗi câu trả lời cho tin bấm nút |
| 3 | **Người tự viết cho AI ngay tuần đầu có retention tuần 1 là 52,5% (52/99), người không viết là 38,4% (165/430).** Trong mẫu, tin trả lời bạn học AI có **17,6% `neu_y_rieng`** (6/34), tin hỏi chỉ có **1,2%** (3/253). **H2 đúng về tương quan. H1 đúng một phần**: tin trả lời cũng có 65% là `dap_ngan` | Người đã chủ động hỏi thì vốn có động lực hơn (tự chọn nhóm). Lời hỏi ngược của bạn học AI tạo ra tình huống phải giải thích | Không kết luận nhân quả. Nên làm thử nghiệm A/B tăng tần suất hỏi ngược với một nửa lớp, rồi đo retention tuần 1 và tỷ lệ `neu_y_rieng` |

**Giả thuyết ở Bước 1:**
- **H1** đúng một phần: tin trả lời có nhiều tin nêu ý riêng hơn, nhưng đa số vẫn là trả lời ngắn.
- **H2** đúng về tương quan, chưa chứng minh được nhân quả.
- **H3** đúng.
