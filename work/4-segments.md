# Chặng 4 · Phân nhóm, pro user, trả lời sếp

> **Cơ sở tính:**
> - Đã bỏ `dev` và `labcoach-k3`.
> - Người hoạt động là người có dấu vết trong 07/10–30/11: **595 người** (N2 ở Chặng 2).
> - "Tin tự viết" là tin không phải câu do nút sinh ra, không chép nguyên câu gợi ý trên slide, và không phải câu nút "Mình chưa rõ ý".

## Định nghĩa nhóm

Chia theo hai trục số đếm hành vi, không dùng nhãn:
1. **Độ đều đặn:** số ngày có hoạt động học (02, 04, 05, 08).
2. **Mức chủ động:** số tin tự viết, số lần trả lời bạn học AI, số ý viết trong Sổ.

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---:|---:|
| **Ghé qua** | ≤2 ngày hoạt động | 309 | 51,9% |
| **Học đều** | ≥3 ngày hoạt động, chưa đạt điều kiện chủ động | 223 | 37,5% |
| **Học chủ động (pro user)** | ≥3 ngày hoạt động **và** đạt một trong ba điều kiện: ≥5 tin tự viết, ≥2 lần trả lời bạn học AI, ≥1 ý trong Sổ | 63 | 10,6% |

Trong 63 pro user: 50 người có ≥5 tin tự viết, 20 người trả lời bạn học AI ≥2 lần, 19 người viết Sổ. Một người có thể đạt nhiều điều kiện.

**Kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ:**
- Tra `nhom_lop` của cả 63 người: 60 người `AI20K Level 3-4`, 2 người `3B`, 1 người `3A`.
- **Không có** `dev`, `labcoach-k3` hay `(không ghi)`.
- 4 pro user được đọc kỹ đều thuộc `AI20K Level 3-4`.
- Đã kiểm thêm người "nhiều" chỉ vì bấm nút:
  - HV0C9965 có 72 tin nhưng **0 tin tự viết**, nên không vào nhóm chủ động theo điều kiện tin tự viết.
  - HV88FD8F có 47 tin, cũng 0 tin tự viết.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video | Trợ giảng AI | Sổ hiểu bài |
|---|---|---|---|
| Ghé qua (309) | Trung vị mở 2 video, xem hết 0. **12,0%** xem hết ≥1 video | 18,1% có ≥1 tin tự viết. 215 tin tự viết, 35 tin bấm nút. 1,0% trả lời bạn học AI | 10,4% mở sổ, 2,6% viết |
| Học đều (223) | Trung vị mở 7, xem hết 1. **55,2%** xem hết ≥1 video | 25,1% có ≥1 tin tự viết. **112 tin tự viết, 387 tin bấm nút**. 3,1% trả lời bạn học AI | 23,8% mở sổ, 0% viết |
| Chủ động (63) | Trung vị mở 12, xem hết 5. **77,8%** xem hết ≥1 video | 87,3% có tin tự viết. 661 tin tự viết, 246 tin bấm nút. **49,2%** trả lời bạn học AI | 47,6% mở sổ, 30,2% viết |

**Tránh vòng lặp:**
- Cột Trợ giảng AI và Sổ của nhóm chủ động **cao là do chính định nghĩa**, nên không dùng để kết luận nhóm này khác.
- Cột **Video không nằm trong định nghĩa** (chỉ có số ngày). Ở cột này ba nhóm vẫn khác rõ: 12% → 55% → 78% xem hết ≥1 video.
- Điều lạ ở nhóm "Học đều": họ dùng AI chủ yếu bằng **nút có sẵn**, cứ 1 tin tự viết thì có 3,5 tin bấm nút.

## Chân dung 4 pro user (mỗi người đọc 2)

Bốn người được chọn từ nhóm chủ động, theo số tin tự viết, số lần trả lời bạn học AI và số ý trong Sổ. Chúng tôi cố ý lấy **bốn kiểu khác nhau**: dùng Sổ nhiều, trả lời bạn học AI nhiều, nhắn Snoop nhiều, và kiểu cân bằng. Nhãn A được gắn cho **toàn bộ 174 tin** của 4 người, bằng model và cùng bộ luật v1. Người 1 và người 2 kiểm lại cột "Người đọc".

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| **HVFE6ABE** | 15 ngày hoạt động trong 09–25/11, gần như mỗi ngày học. Học hai khung **8–9h và 22–23h**. Mở 57 video, xem hết 53 | Xin **ví dụ thực tế** cho khái niệm (T00832–T00834), hỏi sâu về RAG (T01431, T01433), hỏi vì sao tính tiền cả đầu vào và đầu ra rồi tự so sánh với tin nhắn giữa người với người (T01491). Hay hỏi ở **slide câu gợi ý cuối phần**. Viết **19 ý trong Sổ, 9 ý viết lại ≥2 lần** | 51 tin: bam_nut 30 (11 tin "vì sao mình chọn sai"), tu_hoi 9, hoi_sau 7, neu_y_rieng 4, dap_ngan 1 | **Sâu thật** ở phần tự viết: 11/21 tin tự viết là đào sâu hoặc nêu ý. Cộng thêm việc sửa ý trong Sổ sau góp ý | Để **hiểu**. Dùng nút "vì sao sai" sau mỗi lần sai quiz (11 lần) để hiểu lỗi, không để lấy đáp án trước | **2/5 tốt.** T00830 ✓ trả lời đúng ý. T01491 ✓ giải thích đúng phép so sánh. T00833 ✗ **từ chối nhầm**, nói "bài chỉ giới thiệu lớp học" trong khi đang ở ngày 2. T00972 ✗ **lạc đề**, chèn lời chào của bài. T01877 ✗ trả lời về một câu quiz khác (sampling) | Người 1 |
| **HV2CCF09** | 5 ngày. Chat dồn vào 2 đợt: 11/11 lúc 9–10h và 15/11 lúc 22–23h. Mở 24 video, xem hết 21. Không tua lần nào | Gần như toàn bộ là **trả lời bạn học AI** (30/38 tin) ở ngày học 3, 5 và 8 (agent, eval, thiết kế nhiều agent) | 38 tin: neu_y_rieng 12, dap_ngan 22, hoi_sau 3, tu_hoi 1, bam_nut 0 | **Sâu thật**: 15/38 tin (39%) là đào sâu hoặc nêu ý có lý do (T01004, T01422, T01441). Nhưng chuỗi 15/11 kéo dài 12 lượt liên tiếp, nhiều câu cụt như "mình ko biết" (T01420), có dấu hiệu bị hỏi ngược quá nhiều | Để **hiểu và tranh luận**. Không bấm nút lần nào | **5/5 tốt.** T00983, T00994, T01005, T01420, T01428 đều chỉ ra **phần đúng và phần còn thiếu** ("gần đúng, nhưng…") và đúng ý bài | Người 1 |
| **HV2F457E** | 15 ngày có dấu vết, nhưng chat chỉ 6 ngày. Học tối (20–22h). Có **422 lần ghi đoạn do chuyển tab**. Mở 17 video, chỉ **xem hết 4** | Hỏi **tài liệu, file, gửi email** (T01321–T01326, T01336, T01380). Hỏi "LLM và AI là gì" **3 lần liền** (T01382–T01384). Hỏi "nội dung chính buổi hôm nay" 3 lần (T01385, T01389, T01391). Chào 5 lần (T01317–T01325). Gửi số điện thoại, email (đã bị che) | 49 tin: tu_hoi 28, coc_loc 8, ngoai_bai 8, hoi_sau 2, neu_y_rieng 1, dap_ngan 1, bam_nut 1 | **Chỉ nhắn nhiều.** 3/49 tin (6%) đào sâu. Đây là người nhắn nhiều thứ 4 sau khi bỏ `dev`, nhưng gần như không học qua chat | Để **lấy tài liệu và tóm tắt**, không phải để hiểu | **3/5 tốt.** T00918 ✓ không đưa đáp án mà gợi ý cách tự giải. T00992 ✓ sửa lại khi hiểu sai câu hỏi. T01336 ✓ không gửi email được nhưng tóm tắt ngay. T01381 ✗ trả lời lạc, đọc lại lời chào bài. T01320 ✗ chào lại kèm trích đoạn giây 0, **lặp y nguyên 4 lần** không nhận ra người học đang kẹt | Người 2 |
| **HV949369** | 8/11–26/11, 8 ngày. Học **khuya 22h–1h**. Mở 25 video, xem hết 23 | Ngày 8/11 hỏi sâu về AI/ML/GenAI, temperature, giới hạn model (T00660–T00682). Từ 9/11 trở đi chủ yếu là **"tóm tắt phần này"** (10 lần: T00698, T00700, T00702, T01168–T01172, T01780, T01781, T01906, T01907) | 36 tin: tu_hoi 17 (10 là xin tóm tắt), bam_nut 7, neu_y_rieng 6, hoi_sau 3, dap_ngan 3 | **Sâu lúc đầu rồi chuyển sang lấy tóm tắt.** 9/36 tin (25%) đào sâu, và cả 9 tin nằm trong phiên đầu tiên (đêm 8/11 sang rạng sáng 9/11) | Lúc đầu để **hiểu** (tự giải thích ba loại AI, T00662). Về sau dùng AI như **máy tóm tắt** | **4/5 tốt.** T00660 ✓ chỉ đúng chỗ lệch. T00677 ✓. T00694 ✓. T01781 ✓ tóm tắt theo hướng khác khi bị hỏi lại. T00669 ✗ **hiểu nhầm** người học đang làm quiz trong khi họ đang tự nêu ví dụ về temperature | Người 2 |

**Tổng chấm 20 câu trả lời của AI: 14/20 tốt.** Có 6 câu lỗi:
- 2 câu lạc đề hoặc đọc lại lời chào (T00972, T01381).
- 2 câu hiểu nhầm ngữ cảnh quiz (T01877, T00669).
- 1 câu từ chối nhầm (T00833).
- 1 câu lặp mà không nhận ra người học đang kẹt (T01320).

## So với số đông

- **Pro user làm điều số đông gần như không làm: trả lời bạn học AI.**
  - Trong 399 người hoạt động từng thấy lời bạn học AI (file 06), chỉ **41 người (10,3%)** trả lời ít nhất một lần.
  - Ở nhóm chủ động là 49,2%. Ở nhóm học đều là 3,1%.
- **Độ sâu trung bình thấp.**
  - Trên mẫu ngẫu nhiên 300 tin, chỉ **13,3%** là `hoi_sau` hoặc `neu_y_rieng`.
  - Ba trong bốn pro user đạt 22–39%. Người còn lại (HV2F457E) chỉ 6%, **thấp hơn cả mức chung**.
  - Vậy "chủ động theo số đếm" chưa chắc là "sâu".
- **Số đông dùng AI qua nút.** Nhóm học đều gửi 387 tin bấm nút và 112 tin tự viết. Pro user tự viết nhiều hơn bấm nút (661 so với 246).
- **Có thể dạy qua thiết kế:**
  - Điều làm HV2CCF09 và HV949369 (ngày đầu) đào sâu là **bị hỏi ngược, rồi được chỉ phần đúng và phần thiếu**.
  - Cơ chế này đã có sẵn trong sản phẩm (bạn học AI), nhưng 90% người học bỏ qua nó.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Độ sâu sinh ra khi người học bị bạn học AI hỏi ngược, không phải khi họ tự hỏi Snoop.**
   - Ở cả ba pro user "sâu", tin nêu ý có lý do đều là câu **trả lời một lời hỏi ngược**: HV2CCF09 (T01004, T01422, T01441), HV949369 (T00676, T00694), HVFE6ABE (T00902, T00903).
   - Trên mẫu 300 tin, `neu_y_rieng` chiếm 17,6% tin trả lời (6/34), nhưng chỉ 1,2% tin hỏi (3/253).
   - Tuy vậy, 65% tin trả lời vẫn chỉ là `dap_ngan`. Hỏi ngược chỉ tạo **cơ hội**, chưa chắc tạo độ sâu.
2. **Nhắn nhiều không phải học sâu. Ba kiểu "nhiều mà nông" lặp lại ở ba người:**
   - **Bấm nút:** HVFE6ABE có 30/51 tin, ví dụ T01735, T01745.
   - **Xin tóm tắt hàng loạt:** HV949369 xin 10 lần, ví dụ T00698, T01170, T01906.
   - **Hỏi lại y nguyên khi chưa được đáp đúng nhu cầu:** HV2F457E, ví dụ T01382–T01384, T01385/T01389/T01391.
   - Kiểu thứ ba còn cho thấy **AI không nhận ra người học đang kẹt**: trả lời giống hệt 3–4 lần (T01320).

**Đề xuất cho sản phẩm:** biến "hỏi ngược và chỉ phần còn thiếu" thành bước mặc định sau câu trả lời cho tin bấm nút và tin xin tóm tắt.
- Sau khi giải thích, Snoop (hoặc Ducky) hỏi **một câu kiểm tra ngắn**.
- Câu người học trả lời được lưu thẳng thành một ý trong Sổ hiểu bài.
- Đo bằng tỷ lệ tin `neu_y_rieng` và tỷ lệ ý được viết lại sau nhận xét, **không đo bằng số tin**.
- Kèm theo: khi người học hỏi lại y nguyên lần thứ 2, AI phải đổi cách trả lời hoặc hỏi lại người học cần gì.

**Sự kiện còn thiếu:**
- **Kết quả câu hỏi bật lên giữa video**, ví dụ `quiz_answered` với mã câu, đáp án chọn, đúng/sai, bỏ qua. Đây là dấu vết gần nhất với "hiểu bài", nhưng log chỉ có `tua_qua_cau_hoi`.
- Câu trả lời cho **"Nhận xét này có giúp bạn hiểu rõ hơn không? Có / Một chút / Không"** trong Sổ. App đã có câu hỏi này nhưng bản xuất không có.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận: Chưa đủ chứng cứ để nói "có giúp hiểu bài".** Sản phẩm đang giúp một nhóm nhỏ học trước đều đặn. Tính năng AI **đáng đầu tư tiếp, nhưng chỉ vào phần làm người học tự giải thích** (bạn học AI hỏi ngược, Sổ hiểu bài), **không vào việc tăng số tin nhắn**.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **35,1%** (209/595) | Người hoạt động có ≥1 video xem ≥80% thời lượng (bỏ đoạn trùng). Chỉ 1/3 người vào app thật sự học xong một bài | Người hoạt động 07/10–30/11, đã bỏ `dev` và `labcoach-k3` |
| **13,3%** (40/300) | Tin gửi AI là đào sâu hoặc nêu ý riêng (`hoi_sau` + `neu_y_rieng`, bộ nhãn A). Trong khi đó **32,1%** tin (668/2.079) là bấm nút hoặc chép câu gợi ý | Mẫu ngẫu nhiên 300 tin, seed 42, sau khi lọc |
| **52,5% so với 38,4%** | Retention tuần 1 của người tự viết cho AI trong tuần đầu (52/99), so với người không tự viết (165/430). Có tương quan, **chưa chứng minh nhân quả** | Cohort có tuần bắt đầu trước hoặc bằng 16/11 (529 người) |

**Một đề xuất cho đội sản phẩm:**
- Sau mỗi câu trả lời cho tin bấm nút hoặc xin tóm tắt, cho bạn học AI hỏi lại **một câu kiểm tra**, rồi lưu câu trả lời thành ý trong Sổ.
- Chạy A/B với một nửa lớp.
- Đo tỷ lệ `neu_y_rieng` và retention tuần 1, **không đo số tin**.
- Đồng thời sửa lỗi từ chối nhầm: 11,3% tin tự viết bị AI từ chối, có câu hỏi đúng bài như T00531, T01526.

**Một điều tracking còn thiếu:**
- **Ghi kết quả câu hỏi giữa video (đúng/sai, bỏ qua)** và **câu trả lời "nhận xét này có giúp bạn hiểu không"**.
- Thiếu hai dấu vết này thì mọi số trên chỉ đo người học **có làm**, chưa đo được người học **có hiểu**.
