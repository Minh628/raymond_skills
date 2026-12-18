---
name: deep-clarify
description: "Phong van sau da vong (ask_question) + Web Search First (search_web) + Decision Lock. Dung khi yeu cau con diem mo hoac cham cong nghe/AI/CVE moi."
---

# /deep-clarify — Phỏng Vấn Sâu Đa Vòng, Web Search First & Decision Lock

> **Zero-Assumption Rule:** CẤM hỏi sơ 3–4 câu rồi tự đoán phần còn lại; CẤM tự áp đặt AI/LLM provider, Tech Stack, DB, Cloud, Payment, Team/Solo hay phạm vi. Lối thoát duy nhất: user gõ rõ **`"tự quyết giúp tôi"`** / **`"fast mode"`** *(vẫn phải liệt kê giả định ở đầu kết quả)*.

## 1. Ba Chế Độ Thực Thi

| Chế độ | Khi nào dùng | `search_web` | `ask_question` | Decision Lock |
|---|---|---|---|---|
| **`full`** | Dự án/kiến trúc lớn, AI pipeline, UI prototype lớn | Bắt buộc trước khi hỏi/tư vấn | Đa vòng tới **0 điểm mù** | **Dừng chờ `Accept`** |
| **`targeted`** | Thiết kế chi tiết, `quick-ship`, khóa Scope bảo mật | Khi chạm công nghệ/CVE/AI/giá | 1–N vòng đúng điểm mở | **Dừng chờ `Accept`** |
| **`light`** | Feature lẻ, debug, refactor, tác vụ ngắn | Chỉ khi lỗi lạ/SDK mới | Chỉ khi thiếu quyết định biên | Chốt inline (5–8 dòng) |

## 2. Quy Trình 5 Bước

1. **Bước 0 — Đọc Ngữ Cảnh Sẵn Có:** Đọc nhanh `STATE.md`, `docs/`, `MINI_SPEC.md`, `PIPELINE_SPEC.md` hoặc lát cắt `rg` — **không hỏi lại thứ đã có sẵn**.
2. **Bước 1 — `Web Search First`:** Bắt buộc `search_web` (ghi ngày + nguồn) trước khi tư vấn nếu chạm: (a) sản phẩm/UI/quy định thật của miền; (b) phiên bản LTS/free tier/deploy; (c) AI/LLM/VLM/OCR provider (Gemini, Claude, OpenAI, DeepSeek, Groq, Local open-weight Ollama/vLLM...), benchmark, giá token, ZDR; (d) OWASP/CVE đúng phiên bản stack.
3. **Bước 2 — Vòng Lặp Phỏng Vấn Thích Ứng:**
   - Hỏi 1–4 câu sắc/lượt (hoặc 1 câu/lượt với `/grill-me`), luôn đặt `(Recommended)` đầu tiên kèm lý do 1 dòng. *(Thiếu tool `ask_question` → in danh sách đánh số & DỪNG CHỜ).*
   - **Adaptive Follow-up Audit:** Mỗi câu trả lời sinh nhánh con (AI → provider/ZDR/budget/fallback; Payment → sandbox/refund/webhook; Team → chia module/Migration Owner; đa OS) → hỏi tiếp tới khi đạt đủ **5 tiêu chí Exit Gate**:
     - [ ] Rõ **Phạm vi** (`In-Scope` & `Out-of-Scope`).
     - [ ] Rõ **Nghiệp vụ / Hành vi** (tác nhân, quyền, luồng chính, bất biến).
     - [ ] Rõ **Công nghệ / Dữ liệu / AI / Ngân sách** (0 tự áp đặt).
     - [ ] Rõ **Ngoại lệ, Bảo mật & Môi trường OS**.
     - [ ] **0 Giả định ngầm** cho bước sắp thực thi.
4. **Bước 3 — Vòng Hỏi Mở (`"Bạn còn cần gì nữa không?"`):**
   - Sau khi đủ 5 tiêu chí Exit Gate, **KHÔNG tự chốt ngay** *(trừ `"fast mode"` / `"tự quyết giúp tôi"`)*. Bắt buộc hỏi user: **"Bạn còn cần gì nữa không?"** (dùng `ask_question` với option `(Recommended) Không, bắt đầu chốt / thực thi` + để user nhập tự do ở `Other`).
   - Nếu user hỏi thêm hoặc bổ sung yêu cầu (vd: *"liệu có phân quyền động không?"*, *"có kết nối OAuth 2.0 không?"*): Agent trả lời/phân tích/chốt dứt điểm phần đó (kèm `search_web` hoặc hỏi nhánh con nếu phát sinh điểm mờ), xong rồi **hỏi tiếp `"Bạn còn cần gì nữa không?"`**.
   - Chỉ thoát vòng lặp sang Bước 4 khi user trả lời **"Không"**.
5. **Bước 4 — `Decision Lock`:** In bảng chốt quyết định ngắn (+ `Out-of-Scope` + ngày/nguồn `search_web`). Chế độ `full`/`targeted` **BẮT BUỘC DỪNG chờ `Accept`**; `light` chốt inline rồi bắt đầu làm.
