# Chặng 1 · Hiểu sản phẩm

> Dùng thử ngày 03/12/2026 trên preclass-online.com, bài **Ngày 1 · AI & LLM Foundation** (Phần 3 «Huấn luyện và giới hạn của model», bài giảng slide có thuyết minh).
> Số liệu trong file này tính từ `data/`, **đã bỏ 26 tài khoản nhóm `dev` (5) và `labcoach-k3` (21)**. Quyết định lọc đầy đủ (N1) nằm ở Chặng 2.

## Bản đồ dấu vết (Bước 1)

Cột thứ hai ghi **dấu vết dự kiến**, suy ra từ mô tả data. Chúng tôi không xem được log của chính mình vì bản xuất dừng ở 30/11. Số trong ngoặc được đếm từ data.

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| 0 · Đăng nhập, mở **Lớp học AI** | `02_app_sessions`: `logged_in`, `session_started`, `view_opened` | `thoi_diem_vn`, `thiet_bi`, `man_hinh = classroom` | **Nói được:** lúc nào vào app, bằng thiết bị gì, mở màn nào. **Không nói được:** phiên kết thúc lúc nào. Cả bộ data chỉ có 62 `logged_out` trên 1.810 `logged_in`, nên không tính được độ dài phiên. Một tab để mở cả tuần vẫn chỉ là một phiên |
| 1 · Mở video, xem từ 0:00 tới 3:07 (có lúc phát 1.5×), dừng, tua | `04_video_events`: `video_opened` → các `video_segments_flushed` → `video_seeked` → `video_ended` | `mo_tu_giay = 0`, `cac_doan_da_xem`, `ly_do_ghi`, `toc_do_phat`, `tua_tu_giay` / `tua_den_giay` | **Nói được:** những đoạn giây nào của video đã được phát. **Không nói được:** người học có đang nhìn màn hình không. **Dấu vết có thể nói sai:** lần đầu tôi chỉ phát khoảng 1:25 trên một phần dài 2:11 nhưng phần đó vẫn chạy tới cuối. Trong data có **100 / 1.981 cặp người × video có `video_ended` nhưng phần đã xem (bỏ trùng) dưới 90%**, trong đó 63 cặp dưới 50%. Nếu cộng thẳng các đoạn mà không bỏ trùng thì **949 / 2.945 cặp vượt 100%** |
| 1b · Đổi tốc độ 1.5× | `04`: `toc_do_phat` trên `video_segments_flushed` | `toc_do_phat` | **Dấu vết có thể nói sai:** ở 1.5×, trình phát hiển thị độ dài 2:11. Ở 1× cùng phần đó hiển thị 3:16 (ảnh `img/video-3p07.png`). Vậy giây trong log là **giây của video, không phải thời gian người học bỏ ra**. Trong data chỉ **18 / 28.694 lần ghi** có tốc độ khác 1. Hoặc gần như không ai đổi tốc độ, hoặc cột này ghi thiếu. Cần kiểm thêm trước khi dùng cho metric "thời gian học" |
| 2 · Trả lời câu hỏi bật lên giữa video (chọn B, gửi, được báo đúng) | **Không có dòng nào ghi đáp án.** Chỉ có `video_seeked` với `tua_qua_cau_hoi = 1` khi tua vượt câu hỏi (25 dòng), và `dang_lam_bai` ở file 05 nếu người học hỏi trong lúc làm | — | **Không để lại dấu vết.** Data không biết người học có trả lời câu hỏi giữa video không, trả lời đúng hay sai. Đây lại là tín hiệu gần nhất với "hiểu bài" (ảnh `img/quiz-giua-video.png`). App còn có nút **Bỏ qua** câu hỏi, cũng không có trong data |
| 3 · Tự gõ hỏi Snoop "Lost in the middle là gì" | `05_tutor_chat`: một dòng `kenh = video_question`, `kieu = question` | `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `vi_tri_trong_video_giay`, `ngay_hoc`, `do_tre_ms` | **Nói được:** hỏi gì, ở giây nào của bài, AI trả lời gì, trả lời nhanh hay chậm. **Không nói được:** người học có hiểu sau câu trả lời không, có bấm vào link mốc "Phần 3 · 02:34" mà Snoop gợi ý để xem lại không. **Dấu vết có thể nói sai:** câu tôi tự gõ gần giống câu gợi ý có sẵn trên slide. Log không phân biệt được người học tự nghĩ ra câu hỏi hay chép lại câu gợi ý |
| 4 · Naveen hỏi, tôi bấm trả lời Naveen | Lời của Naveen: `06_ai_classmate_messages`. Câu tôi trả lời: `05`, `kenh = video_discussion_reply`, `kieu = reply` | `agent`, `loi_ai_ma` (06). `dang_tra_loi_loi_ai_ma`, `agent_duoc_goi`, `agent_tra_loi` (05) | **Dấu vết có thể nói sai, thứ nhất:** tôi trả lời Naveen nhưng **Snoop** là bên đáp lại (ảnh `img/tra-loi-naveen.png`). Trong data, **86 / 207 tin trả lời** có `agent_duoc_goi` khác `agent_tra_loi`. **Thứ hai:** câu tôi trả lời có chữ "vì" nhưng chỉ lặp lại phép tính Snoop vừa nói. Nhìn qua thì giống "nêu ý riêng" nhưng thực chất là chép lại. **Thứ ba:** file 06 ghi lại lời của bạn học AI **mỗi lần đoạn video đó được xem lại**. Có 16.376 dòng nhưng chỉ 9.613 cặp người × lời khác nhau |
| 5 · Bôi đen câu gợi ý trên slide, bấm **Hỏi tutor** | `05`: một dòng `kieu = question`, câu do app tự điền "…giải thích giúp mình đoạn này trong bài giảng: …" | `cau_hoc_vien_viet` | **Dấu vết có thể nói sai:** câu do app sinh ra nhưng nằm trong cùng cột với câu người học tự viết, cột `kieu` vẫn là `question`. Trong data có **423 tin bấm nút từ slide và 103 tin "Vì sao mình chọn sai câu này?"**, tức **526 / 2.079 tin (25,3%)**. Chỉ tách được bằng cách lọc theo nội dung câu. App hiện tại tự thêm "@Snoop" vào đầu câu (ảnh `img/bam-nut-hoi-tutor.png`), nhưng trong data **0 / 423** câu bắt đầu bằng "@". Như vậy app đã đổi sau ngày xuất data, và nếu lọc theo dạng câu mới thì sẽ sót |
| 6 · Mở **Sổ hiểu bài**, viết ý "Hallucination…", nhờ Snoop nhận xét | `08_notebook_events`: `so_hieu_bai_opened` → `so_hieu_bai_reviewed`. `07_notebook_entries`: một dòng | `so_y_da_viet`, `lan_nho_nhan_xet` (08). `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet` (07) | **Nói được:** người học có tự viết ý không, nhờ nhận xét mấy lần, Snoop khen và góp ý gì. **Không nói được:** file 07 chỉ giữ **bản cuối**, không thấy bản trước và sau khi sửa. Có `so_hieu_bai_closed` chỉ **19** lần trên **487** lần mở sổ, nên cột `so_giay` gần như không dùng được. **Không có trong data:** nhãn mức "Cần củng cố", nút "Hỏi Snoop thêm về ý này", và câu hỏi **"Nhận xét này có giúp bạn hiểu rõ hơn không? Có / Một chút / Không"** (ảnh `img/so-hieu-bai-nhan-xet.png`). Câu hỏi này là tín hiệu gần nhất với "đã hiểu" mà app đang thu, nhưng bản xuất không có |
| 6b · Nút "Nghe lại 01:22 · đoạn nên xem lại" sau nhận xét | `08`: `so_hieu_bai_nghe_lai` | `y_chinh`, `so_giay` | Biết người học bấm nghe lại đoạn nào (56 lần trong data). Không biết sau đó họ có viết lại ý tốt hơn không, trừ khi nối thêm với `so_lan_nho_nhan_xet` |

**Tính năng có trên app nhưng chưa thấy trong data:** chuỗi ngày học (biểu tượng 🔥), thông báo "Đã khôi phục phiên học", nút **Ghi vào sổ** ngay trên slide, link mốc thời gian trong câu trả lời của Snoop, nút **Bỏ qua** câu hỏi giữa video, Bảng thẻ, Ghi chú tự do, câu hỏi phản hồi "Nhận xét này có giúp bạn…". Theo đề, đây là phát hiện: bản xuất 30/11 cũ hơn app.

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

Ảnh thêm: [câu hỏi giữa video](./img/quiz-giua-video.png) · [bôi đen slide](./img/boi-den-slide.png) · [câu hỏi do app tự điền và câu trả lời](./img/bam-nut-hoi-tutor.png) · [Naveen hỏi](./img/naveen-hoi.png) · [tôi trả lời Naveen](./img/tra-loi-naveen.png) · [nhận xét trong Sổ hiểu bài](./img/so-hieu-bai-nhan-xet.png) · [video 3:07 ở tốc độ 1×](./img/video-3p07.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao:

**Có giúp.** Snoop trả lời đúng điều tôi hỏi trong 3 gạch ý ngắn: model bỏ sót thông tin nằm giữa prompt dài, nên đặt điều quan trọng ở đầu hoặc cuối, và bàn to hơn không tự làm kết quả tốt hơn. Snoop còn **chỉ về đúng mốc trong bài** (Phần 3 · 02:34) để xem lại. Tuy vậy, tôi chỉ *cảm thấy* đã hiểu. Tôi chưa làm gì để chứng minh điều đó, và log cũng chỉ ghi được rằng Snoop đã trả lời (output), không ghi được tôi đã hiểu chưa (outcome).

## Core Action Card (Bước 2)

**Core job của người học:** trước buổi lớp, nắm được các ý chính của bài hôm đó đủ để **tự giải thích lại và theo kịp, tham gia được** trong buổi lớp. Không có Preclass thì người học vẫn phải làm việc này, bằng cách đọc slide hoặc xem bản ghi.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | **Người học** của một lớp thật · **học trước và tự kiểm** · với **nội dung của một ngày học N** · **xong** khi trong cùng đợt học của ngày N, họ vừa xem phần lớn bài giảng (ít nhất một video phủ ≥80% thời lượng, đoạn trùng chỉ tính một lần) **vừa** có ít nhất một hành động tự tạo ra ý: tin tự viết hỏi AI (không tính bấm nút), trả lời bạn học AI, hoặc viết một ý vào Sổ | Người học **tự diễn đạt đúng** một ý chính của ngày N. Dấu vết gần nhất: một ý trong Sổ được Snoop nhận xét, đặc biệt khi người học **viết lại sau góp ý** (`so_lan_nho_nhan_xet ≥ 2`) | "Mở app" hay "mở video" chỉ cho biết người học đã tới, chưa cho biết họ đã học. Một người mở video rồi để chạy ở tab khác có đủ `video_opened`, thậm chí có cả `video_ended` (100 cặp đã thấy ở trên), mà không nhận được giá trị gì |
| Xem video | Người học · xem bài giảng của ngày N · **xong** khi phần đã phát, sau khi bỏ đoạn trùng, đạt ≥80% độ dài video (`cac_doan_da_xem` so với `do_dai_giay`) | Người học **đi qua đủ các ý chính** của video. Câu hỏi giữa video là bằng chứng tốt hơn nhưng không có trong data | `video_opened` là output của trình phát. `video_ended` cũng bị sinh ra khi tua tới cuối. Đo giá trị phải dựa trên phần nội dung đã thật sự phát |
| Trợ giảng AI | Người học · **tự viết** một câu hỏi hoặc câu trả lời về bài (bỏ 25,3% tin do bấm nút) · với Snoop hoặc bạn học AI · **xong** khi chỗ vướng được gỡ: người học không phải hỏi lại cùng ý, mà hỏi sâu hơn (`hoi_sau`), nêu ý riêng (`neu_y_rieng`) hoặc học tiếp | Lượt hỏi đáp làm người học **tiến thêm một bước**: hỏi sâu hơn hoặc tự nêu được ý. Log không ghi điều này trực tiếp. Phải suy từ tin tiếp theo, qua nhãn ở Chặng 3 | "AI đã trả lời" chỉ là output. Số tin nhắn cao có thể vì AI trả lời chưa trúng nên phải hỏi lại, hoặc vì người học bấm nút gợi ý nhiều lần. Tôi trả lời Naveen bằng chính phép tính Snoop vừa nói, tức là có nhắn nhưng không tạo thêm ý mới |
| Sổ hiểu bài | Người học · **viết lại một ý chính bằng lời mình** · trong Sổ của ngày N · **xong** khi bản viết được Snoop nhận xét (`so_hieu_bai_reviewed`). Mức cao hơn: sửa lại sau góp ý | Người học **sửa được ý của mình sau góp ý** (`so_lan_nho_nhan_xet ≥ 2`, có ở 37 / 103 ý trong data). Tín hiệu tốt nhất là câu trả lời "Có" cho "Nhận xét này có giúp bạn hiểu rõ hơn không?", nhưng **chưa có trong data** | Mở tab sổ không phải là dùng sổ: **115 người mở sổ nhưng chỉ 27 người viết** ít nhất một ý. Ở lần thử, tôi viết một câu và bị đánh giá "Cần củng cố", nghĩa là viết rồi vẫn chưa chắc đã hiểu |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action (học trước và tự kiểm nội dung của một ngày học) **thường xảy ra theo từng đợt, bám theo lịch khoá học**: nội dung ngày N được học dồn trong 1–2 ngày lịch quanh buổi học tương ứng, chủ yếu vào ngày thường, buổi sáng 8–9h và đầu giờ chiều. Lý do là người học dùng Preclass để chuẩn bị cho **buổi lớp**, không phải để học hằng ngày theo thói quen. Vì vậy **nhịp đo hợp là theo tuần học của khoá** (mỗi tuần: người học có hoàn thành core action cho các ngày học của tuần đó không), **không phải DAU hay "số ngày mở app"**.

**Quan sát từ `02_app_sessions.csv` và `04_video_events.csv`**

Đã bỏ 26 tài khoản `dev` và `labcoach-k3`. Người hoạt động được tính từ các file 02, 04, 05.

1. **Nội dung từng ngày học được xem dồn vào một ngày lịch, và tiến dần đều.** Ngày học có video được mở nhiều nhất vào ngày lịch nào:

   | Ngày học | 1 | 3 | 5 | 6 | 7 | 8 | 9 | 10 |
   |---|---|---|---|---|---|---|---|---|
   | Ngày lịch đông nhất | T2 09/11 | T4 11/11 | T5 12/11 | T6 13/11 | T7 14/11 | T2 16/11 | T3 17/11 | T4 18/11 |
   | Tỷ lệ lượt mở rơi vào ngày đó | 390/2.542 | 230/840 | 227/663 | 260/635 | 168/514 | 330/601 | 201/471 | 71/186 |

   Mỗi ngày thường gần như ứng với một ngày học mới. Ngày học 8 có tới 55% lượt mở rơi vào đúng thứ Hai 16/11. Khoá cũ cũng vậy: ngày học 26 và 27 gần như chỉ được xem trong 13–15/10.

2. **Vào app theo lịch học, không rải đều.**
   - Thứ Hai và thứ Ba chiếm **809 / 1.899 phiên (42,6%)**, cuối tuần chỉ chiếm 271 (14,3%).
   - Theo giờ, khung **8–9h chiếm 523 / 1.899 phiên (27,5%)**, đỉnh thứ hai là 14h (195 phiên).
   - Data không có lịch buổi lớp. Chúng tôi đoán hai khung giờ này là ngay trước hoặc trong giờ học, và đây chỉ là giả thuyết.
   - 1.703 / 1.899 phiên mở từ máy tính.

3. **Theo từng người, phần lớn chỉ vào 1 ngày mỗi tuần.**
   - Trong 1.237 cặp người × tuần có hoạt động, **737 cặp (59,6%) chỉ có 1 ngày hoạt động**.
   - Trong 683 người hoạt động, trung vị chỉ là 2 ngày hoạt động trong toàn kỳ. **265 người (38,8%) chỉ có đúng 1 ngày.**
   - Nếu đo theo ngày (DAU, retention ngày 1), gần như ai cũng thành "rời bỏ". Trong khi đó, một người vào đúng buổi học bài mới mỗi tuần vẫn có thể là người học tốt.

4. **Nhịp thật khớp với dự đoán, nhưng có hai điểm lạ.**
   - Thứ Sáu 27/11 có 119 người hoạt động và 284 lượt mở video của **ngày học 1**. Có thể đây là một lớp mới bắt đầu, hoặc một đợt ôn lại. Cần kiểm theo `nhom_lop` ở Chặng 2.
   - Ngày 09–10/11 vừa là đợt học ngày 1–4 vừa là lúc hơn 1.000 tài khoản mới được nhập (05/11). Nếu lấy ngày tạo tài khoản làm mốc activation thì sẽ lệch.
