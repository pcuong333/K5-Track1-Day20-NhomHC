# Bộ nhãn B · Người học cần gì khi nhắn AI

**Cách lấy 50 tin:**
- Bắt đầu từ `05_tutor_chat.csv`, bỏ 134 tin của nhóm `dev` (nhóm `labcoach-k3` không có tin nào), còn 2.079 tin.
- Bỏ thêm 30 tin đã có trên phiếu gắn tay, còn 2.049 tin.
- Lấy ngẫu nhiên 50 tin bằng Python `random.seed(2026)`, `random.sample(pool, 50)`. **Không** loại tin bấm nút, vì bộ B hỏi người học **cần gì**, mà tin bấm nút cũng là một nhu cầu.

Bộ B đo **nội dung nhu cầu**, không đo mức chủ động (bộ A đã đo). Một tin bấm nút "giải thích giúp mình đoạn này…" ở bộ A là `bam_nut`, nhưng ở bộ B vẫn là `hieu_khai_niem`.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Muốn hiểu một khái niệm hay cơ chế (là gì, vì sao, khác gì), kể cả kiến thức ngoài bài nhưng để học | T01061 (multi-head khác một head) | T00592 (chunk là gì) | Với `giai_thich_lai`: tin nêu **tên khái niệm cụ thể** thì là `hieu_khai_niem`. Tin chỉ nói "giải thích lại", "chưa hiểu" mà không nêu khái niệm thì là `giai_thich_lai` |
| `giai_thich_lai` | Đã nghe hoặc đọc mà chưa hiểu, xin giải thích lại, kỹ hơn, dễ hơn hoặc thêm ví dụ, không nêu khái niệm mới | T00517 (giải thích chi tiết) | T01882 (giải thích rõ từng phép tính) | Với `hieu_khai_niem` (xem trên). Với `tom_tat_on_tap`: "nói chi tiết" là xin giải thích sâu hơn, "tóm tắt" là xin gom lại |
| `ap_dung` | Hỏi cách dùng kiến thức vào tình huống hay quyết định: khi nào nên, chọn tham số nào, trường hợp nào thì sao | T00625 (khi nào nên giảm ngẫu nhiên) | T01550 (top_k bao nhiêu là tối ưu) | Với `hieu_khai_niem`: "X là gì" là hiểu, "khi nào dùng X / X đặt bao nhiêu" là áp dụng |
| `bai_tap` | Liên quan tới câu hỏi hay bài tập trong bài: hỏi vì sao sai, xin giải thích đáp án, gửi đáp án, tìm câu hỏi, nhờ làm hộ bài | T01442 (vì sao mình chọn sai) | T00465 (vì sao đáp án C đúng) | Với `hieu_khai_niem`: nếu tin gắn với **một câu hỏi hay đáp án cụ thể** thì là `bai_tap`, dù có nhắc khái niệm. Gửi đáp án một chữ ("B") cũng là `bai_tap` |
| `tom_tat_on_tap` | Muốn có cái nhìn tổng: tóm tắt bài hay phần, bài này nói gì, học gì trước, tạo câu ôn, tìm lại đoạn giảng | T00555 (bài giảng này nói về gì) | T02124 (tạo bài trắc nghiệm) | Với `giai_thich_lai`: tóm tắt là **gom nhiều ý**, giải thích lại là **đi sâu vào một ý** |
| `trao_doi_y_kien` | Đối đáp với bạn học AI hoặc Snoop trong thảo luận: đồng ý, phản biện, trả lời câu hỏi ngược | T01008 (có thể là cả hai) | T01419 (nên tìm hiểu logic hệ thống) | Với `bai_tap`: trả lời **câu hỏi ngược của bạn học AI** là trao đổi, trả lời **câu hỏi trắc nghiệm** là bài tập |
| `hau_can_lop_hoc` | Hỏi chuyện tổ chức lớp, tài khoản, tài liệu, lịch, hạn nộp, xin nghỉ, lỗi kỹ thuật | T01970 (hạn nộp lab) | T02049 (mã câu hỏi của bài) | Với `khong_phai_hoc`: hỏi về lớp hay tài liệu **để học** là hậu cần. Chuyện riêng, dò hệ thống AI thì là `khong_phai_hoc` |
| `khong_phai_hoc` | Không có nhu cầu học: chào, thử phá, dò hệ thống, đùa, xúc phạm, chuyện ngoài lề | T00144 (bảo AI "thoát khỏi simulation") | T01331 (chuỗi vô nghĩa đã bị che) | Với `hau_can_lop_hoc` (xem trên) |

**Nhãn "khác" chiếm bao nhiêu % trong 50 tin:** **0%**. Cả 50 tin đều xếp được vào 8 nhãn:

| Nhãn | Số tin trong 50 |
|---|---:|
| `hieu_khai_niem` | 23 |
| `bai_tap` | 6 |
| `trao_doi_y_kien` | 6 |
| `tom_tat_on_tap` | 4 |
| `khong_phai_hoc` | 4 |
| `giai_thich_lai` | 3 |
| `ap_dung` | 3 |
| `hau_can_lop_hoc` | 1 |

Ví dụ thứ hai của `hau_can_lop_hoc` (T01970) lấy ngoài mẫu 50 tin, vì trong mẫu chỉ có 1 tin.

**Nhãn này gợi ra việc gì cho đội sản phẩm:**

| Nhãn | Việc đội sản phẩm có thể làm |
|---|---|
| `hieu_khai_niem` (46% mẫu 50 tin, 43% mẫu 300 tin) | Đây là nhu cầu lớn nhất. Câu trả lời phải bám bài, có mốc video và có câu kiểm tra hiểu |
| `giai_thich_lai` | Thêm nút "giải thích đơn giản hơn / ví dụ khác" thay vì để người học gõ lại |
| `ap_dung` | Gợi ý các câu "khi nào dùng" ngay trên slide |
| `bai_tap` | Câu trả lời cho câu sai nên dẫn về đúng đoạn giảng và hỏi lại, không đưa đáp án ngay |
| `tom_tat_on_tap` | Làm sẵn tóm tắt phần và thẻ ôn, nối với Sổ hiểu bài |
| `trao_doi_y_kien` | Đo chất lượng hỏi ngược của bạn học AI |
| `hau_can_lop_hoc` | Chuyển sang kênh hỗ trợ, không để Snoop từ chối cứng |
| `khong_phai_hoc` | Theo dõi như chỉ số canh chừng về an toàn và mức tập trung |
