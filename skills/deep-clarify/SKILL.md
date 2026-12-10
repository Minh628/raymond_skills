---
name: deep-clarify
description: "Bo may phong van sau da vong (ask_question) + Web Search First (search_web) + Decision Lock dung chung cho moi pha va moi skill (ooad-sdlc, dev-core, quick-ship, ai-eval-lab, security-hunt, global rules). Kich hoat bat cu khi nao yeu cau/pha dang lam con diem mo, can khao sat thuc te/cong nghe/AI model moi nhat, hoac can hoi den khi AI hieu 100% (0 gia dinh ngam) truoc khi thiet ke, lap ke hoach hay code."
---

# /deep-clarify — Bộ Máy Phỏng Vấn Sâu Đa Vòng, Web Search First & Decision Lock

Skill lõi dùng chung (100% đa nền tảng macOS / Linux / Windows) được các pha và skill khác gọi mỗi khi cần **nghiên cứu thực tế (`search_web`)** và **phỏng vấn sâu bằng `ask_question` cho đến khi hiểu trọn vẹn 100%** trước khi sinh tài liệu, sơ đồ, kế hoạch hay mã nguồn.

> **Luật cốt lõi (Zero-Assumption Rule):**
> - **CẤM hỏi sơ 3–4 câu lấy lệ rồi tự đoán phần còn lại.** Phải hỏi nối tiếp nhiều vòng (Adaptive Multi-Round Loop) cho đến khi **không còn bất kỳ giả định ngầm nào**.
> - **CẤM tự áp đặt** AI/LLM provider (VD tự chọn OpenAI), Tech Stack, Database, Cloud, cổng thanh toán, mô hình Team/Solo hay phạm vi khi người dùng chưa xác nhận.
> - **Lối thoát duy nhất:** Chỉ bỏ qua vòng phỏng vấn khi người dùng nói tường minh **`"tự quyết giúp tôi"`** hoặc **`"fast mode"`** *(khi đó vẫn bắt buộc liệt kê rõ danh sách giả định đã tự chọn ở đầu kết quả)*.

---

## 1. Chế Độ Gọi Từ Các Pha & Skill Khác

Mọi skill hoặc pha chỉ cần gọi `/deep-clarify` theo 1 trong 3 mức độ dưới đây (kèm danh sách trục nghiệp vụ/kỹ thuật đặc thù của pha đó):

| Chế độ | Khi nào gọi | `search_web` | Số vòng `ask_question` | Decision Lock |
|---|---|---|---|---|
| **`full`** | `ooad-sdlc` (Pha 0–1, 3d, 4), `ai-eval-lab` (`pipeline-spec`), hoặc khởi tạo dự án/kiến trúc lớn | **Bắt buộc** trước khi hỏi & đề xuất | Đa vòng không giới hạn cho tới khi **0 điểm mù** | **Bắt buộc dừng chờ `Accept`** |
| **`targeted`** | `ooad-sdlc` (Pha 2a, 2b, 3a, 3b, 3c, 5, 7, 8), `quick-ship` (Discuss), `security-hunt` (Scope Lock) | Bắt buộc nếu chạm công nghệ, CVE/OWASP, AI model, giá/deploy | 1 đến nhiều vòng theo đúng các điểm mở của pha | **Bắt buộc dừng chờ `Accept`** |
| **`light`** | `dev-core` (`feature-build`, `fast-fix`, `refactor`, `test-code`) hoặc yêu cầu lẻ qua Global Rule | Chỉ gọi khi gặp lỗi lạ, API phiên bản mới, nâng cấp lib/dịch vụ thứ 3 | Chỉ hỏi nếu thiếu thông tin/quyết định biên — hỏi đủ ý rồi làm | Chốt gọn inline (hoặc Micro-Plan 5–8 dòng nếu sửa lớn) |

---

## 2. Quy Trình 4 Bước Bắt Buộc

### Bước 0 — Đọc Trước Ngữ Cảnh Sẵn Có (Không Hỏi Lại Thứ Đã Biết)
- Trước khi đặt câu hỏi đầu tiên, đọc lướt nguồn chân lý hiện có của dự án (`STATE.md`, `docs/`, `MINI_SPEC.md`, `PIPELINE_SPEC.md`, hoặc vùng code liên quan bằng `rg`/`graphify`).
- Tuyệt đối không hỏi lại thông tin đã được chốt rõ trong tài liệu; chỉ khoanh vùng **các điểm chưa rõ, mâu thuẫn, hoặc nhánh quyết định mới phát sinh**.

### Bước 1 — `Web Search First` (Nghiên Cứu Trước Khi Tư Vấn)
Khi bài toán chạm bất kỳ nhóm nào sau đây, **BẮT BUỘC gọi `search_web` trước khi đặt câu hỏi lựa chọn**:
1. **Khảo sát miền & sản phẩm thực tế:** 2–3 ứng dụng/hệ thống thật cùng lĩnh vực, quy trình chuẩn, quy định pháp lý/nghiệp vụ hiện hành.
2. **Công nghệ, Framework & Phiên bản LTS:** Phiên bản ổn định mới nhất, mức độ bảo trì, giới hạn free tier, chi phí deploy.
3. **AI / LLM / VLM / OCR Provider:** So sánh model hiện hành (Gemini, Claude, OpenAI, DeepSeek, Groq, Local open-weight Ollama/vLLM, OCR engine...), benchmark, bảng giá token, chính sách bảo mật dữ liệu (ZDR).
4. **Bảo mật & Kiểm thử:** OWASP mới nhất, CVE/advisory theo đúng phiên bản stack mục tiêu, kỹ thuật test/video mới nhất.

> **Yêu cầu truy vết:** Luôn ghi lại **ngày tra cứu + nguồn tham khảo** để chuyển vào tài liệu đầu ra (`ADRs.md`, `DAC_TA_NGHIEP_VU.md`, `PIPELINE_SPEC.md`, `TEST_PLAN.md`...).

### Bước 2 — Vòng Lặp Phỏng Vấn Sâu Thích Ứng (`ask_question` Loop)
Thực hiện lặp lại chu trình sau cho đến khi đạt **Độ rõ 100%**:

1. **Gom nhóm sắc nét (1–4 câu/lượt):** Dùng tool `ask_question` (mỗi câu đặt phương án `(Recommended)` đầu tiên kèm lý do ngắn 1 dòng dựa trên kết quả `search_web`/kinh nghiệm).
   - *Fallback đa môi trường:* Nếu môi trường không hỗ trợ tool `ask_question`, in danh sách câu hỏi đánh số rõ ràng kèm `(Recommended)` và **DỪNG CHỜ người dùng trả lời** — tuyệt đối không tự trả lời thay để làm tiếp.
2. **Kiểm toán Điểm Mù sau mỗi lượt (Adaptive Follow-up Audit):** Ngay khi người dùng trả lời xong 1 lượt, AI phải tự rà:
   - *Câu trả lời mới có đẻ ra nhánh quyết định con không?*
     - VD: User chọn "có tích hợp AI" → lượt sau bắt buộc hỏi tiếp: Provider/Model nào? Privacy/ZDR? Giới hạn chi phí/độ trễ? Chiến lược fallback/mock 0-key?
     - VD: User chọn "có thanh toán / cọc" → lượt sau bắt buộc hỏi tiếp: Cổng thật hay Sandbox/Mock? Chính sách hủy/hoàn tiền? Xử lý webhook lặp/trễ?
     - VD: User chọn "làm theo Team" → lượt sau bắt buộc hỏi tiếp: Số thành viên, trình độ stack từng người, chia phân hệ, ai giữ Migration Owner?
     - VD: User gửi cho nhiều máy/đồng đội → hỏi rõ OS (macOS / Linux / Windows), cách chạy local (Docker / native), không khóa cứng đường dẫn máy cá nhân.
   - *Còn câu nào trong đầu kiểu "tôi tạm giả định là..." không?* → **Nếu CÒN thì BẮT BUỘC hỏi tiếp vòng mới!**
3. **Điều kiện thoát vòng lặp (Exit Gate — Chỉ dừng hỏi khi ĐỦ 5 tiêu chí liên quan):**
   - [ ] **Phạm vi:** Rõ mục tiêu cốt lõi (`In-Scope`) và danh sách không làm (`Out-of-Scope`).
   - [ ] **Nghiệp vụ / Hành vi:** Rõ tác nhân, quyền hạn, luồng chính và các quy tắc bất biến (nếu là pha nghiệp vụ/tính năng).
   - [ ] **Công nghệ / Dữ liệu / AI / Chi phí:** Chốt rõ stack, nguồn dữ liệu, dịch vụ thứ 3/AI provider, ngân sách — **0 lựa chọn tự áp đặt**.
   - [ ] **Ngoại lệ, Bảo mật & Môi trường:** Rõ ca biên/lỗi quan trọng, mức bảo mật và tương thích OS (macOS/Linux/Windows).
   - [ ] **0 Giả định ngầm:** AI có thể trả lời chính xác mọi câu hỏi kiến trúc/nghiệp vụ của bước sắp làm mà không phải đoán mò.

### Bước 3 — Cổng Khóa Quyết Định (`Decision Lock`)
Sau khi thoát Bước 2:
1. Trình bày **Bảng Chốt Quyết Định** ngắn gọn gồm:
   - Các quyết định đã thống nhất theo từng nhóm trục.
   - Phần **Ngoài phạm vi (`Out-of-Scope`)**.
   - **Ngày tra cứu & nguồn `search_web`** (nếu có).
2. Với chế độ **`full`** và **`targeted`**: **BẮT BUỘC DỪNG chờ người dùng xác nhận (`Accept` / điều chỉnh)** rồi mới bàn giao về pha/skill gọi để sinh file/sơ đồ/code.

---

## 3. Quality Gate (Trước Khi Trả Quyền Về Pha Gọi)

- [ ] Đã đọc ngữ cảnh có sẵn trước khi hỏi (không hỏi thừa).
- [ ] Đã chạy `search_web` cho mọi quyết định công nghệ, AI model, phiên bản LTS, CVE hoặc khảo sát thực tế (có ghi ngày tra cứu).
- [ ] Đã phỏng vấn đủ số vòng cần thiết cho tới khi **0 còn giả định ngầm** (không dừng sớm sau 3–4 câu sơ sài).
- [ ] Không tự ý chọn thay AI provider, Tech Stack, DB, Cloud hay phạm vi.
- [ ] Đã khóa rõ tại **Decision Lock** và chờ người dùng xác nhận (`full`/`targeted`).
