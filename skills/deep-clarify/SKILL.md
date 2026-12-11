---
name: deep-clarify
description: "Bo may phong van sau da vong (ask_question) + Web Search First (search_web) + Decision Lock doc lap moi AI/IDE. Dung bat cu khi nao yeu cau con diem mo, de phat sinh gia dinh ngam, hoac cham cong nghe/AI model/CVE/san pham thuc te truoc khi thiet ke, lap ke hoach hay code."
---

# /deep-clarify — Phỏng Vấn Sâu Đa Vòng, Web Search First & Decision Lock

Skill lõi **100% độc lập & đa nền tảng** (chạy một mình hoặc làm Soft Hook cho bất kỳ quy trình thiết kế/code nào) để đảm bảo **0 giả định ngầm** trước khi tạo tài liệu, sơ đồ, kế hoạch hay mã nguồn.

> **Luật Cốt Lõi (Zero-Assumption Rule):**
> - **CẤM hỏi sơ 3–4 câu lấy lệ rồi tự đoán phần còn lại.** Hỏi nối tiếp nhiều vòng (Adaptive Multi-Round Loop) cho tới khi hết điểm mù.
> - **CẤM tự áp đặt** AI/LLM provider, Tech Stack, Database, Cloud, Payment, Team/Solo hay phạm vi khi người dùng chưa xác nhận.
> - **Lối thoát duy nhất:** Người dùng nói tường minh **`"tự quyết giúp tôi"`** hoặc **`"fast mode"`** *(vẫn phải liệt kê danh sách giả định đã chọn ở đầu kết quả)*.

---

## 1. Ba Mức Độ Thực Thi

| Chế độ | Khi nào dùng | `search_web` | Vòng `ask_question` | Decision Lock |
|---|---|---|---|---|
| **`full`** | Khởi tạo dự án/kiến trúc lớn, thiết kế hệ thống AI/pipeline, UI prototype lớn | **Bắt buộc** trước khi hỏi & đề xuất | Đa vòng không giới hạn tới khi **0 điểm mù** | **Bắt buộc dừng chờ `Accept`** |
| **`targeted`** | Pha thiết kế chi tiết, dự án nhanh (`quick-ship`), khóa Scope bảo mật | Bắt buộc nếu chạm công nghệ, CVE/OWASP, AI model, giá/deploy | 1 đến nhiều vòng theo đúng các điểm mở | **Bắt buộc dừng chờ `Accept`** |
| **`light`** | Feature lẻ, debug, refactor hoặc tác vụ ngắn | Chỉ gọi khi gặp lỗi lạ, API/SDK mới, nâng cấp lib | Chỉ hỏi nếu thiếu quyết định biên | Chốt gọn inline (hoặc Micro-Plan 5–8 dòng) |

---

## 2. Quy Trình 4 Bước Bắt Buộc

### Bước 0 — Đọc Ngữ Cảnh Sẵn Có (Không Hỏi Lại Thứ Đã Biết)
- Đọc lướt nguồn chân lý sẵn có của repo (`STATE.md`, `docs/`, `MINI_SPEC.md`, `PIPELINE_SPEC.md`, hoặc vùng code liên quan qua `rg`/AST). Chỉ khoanh vùng điểm chưa rõ, mâu thuẫn hoặc nhánh quyết định mới phát sinh.

### Bước 1 — `Web Search First` (Nghiên Cứu Trước Khi Tư Vấn)
Bắt buộc gọi `search_web` trước khi đưa lựa chọn khi bài toán chạm:
1. **Miền & Sản phẩm thật:** 2–3 ứng dụng/mẫu UI thực tế cùng lĩnh vực, quy trình chuẩn, quy định hiện hành.
2. **Công nghệ & Phiên bản LTS:** Bản ổn định mới nhất, mức bảo trì, free tier, chi phí deploy.
3. **AI / LLM / VLM / OCR Provider:** So sánh model hiện hành (Gemini, Claude, OpenAI, DeepSeek, Groq, Local open-weight Ollama/vLLM...), benchmark, bảng giá token, Zero Data Retention (ZDR).
4. **Bảo mật & Kiểm thử:** OWASP/CVE mới nhất đúng phiên bản stack mục tiêu.
*(Luôn ghi **ngày tra cứu + nguồn tham khảo** để chuyển vào tài liệu đầu ra.)*

### Bước 2 — Vòng Lặp Phỏng Vấn Thích Ứng (`ask_question` Loop)
1. **Gom nhóm sắc nét (1–4 câu/lượt, hoặc 1 câu/lượt khi kết hợp `/grill-me`):** Luôn đặt `(Recommended)` đầu tiên kèm lý do 1 dòng dựa trên `search_web`/kinh nghiệm. *(Môi trường không có tool `ask_question` → in danh sách đánh số rõ ràng và DỪNG CHỜ người dùng trả lời).*
2. **Adaptive Follow-up Audit sau mỗi lượt:** Rà ngay câu trả lời mới có đẻ nhánh con không (VD chọn AI → hỏi provider/ZDR/budget/fallback; chọn thanh toán → hỏi sandbox/hoàn tiền/webhook; chọn Team → hỏi số người/chia module/Migration Owner; dùng nhiều OS → hỏi macOS/Linux/Windows). Còn bất kỳ ý *"tạm giả định..."* nào → **hỏi tiếp vòng mới**.
3. **Exit Gate (Chỉ dừng hỏi khi đủ 5 tiêu chí liên quan):**
   - [ ] Rõ **Phạm vi** (`In-Scope` & `Out-of-Scope`).
   - [ ] Rõ **Nghiệp vụ / Hành vi** (tác nhân, quyền, luồng chính, bất biến).
   - [ ] Rõ **Công nghệ / Dữ liệu / AI / Ngân sách** (0 tự áp đặt).
   - [ ] Rõ **Ngoại lệ, Bảo mật & Môi trường OS**.
   - [ ] **0 Giả định ngầm** cho bước sắp thực thi.

### Bước 3 — Cổng Khóa Quyết Định (`Decision Lock`)
- Trình bày **Bảng Chốt Quyết Định** ngắn gọn (Quyết định theo trục + `Out-of-Scope` + Ngày tra cứu & nguồn `search_web`).
- Chế độ `full` / `targeted`: **BẮT BUỘC DỪNG chờ người dùng xác nhận (`Accept`)** trước khi thực thi.
