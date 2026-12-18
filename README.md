# Lập Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA) nộp Cục A05

> **Nhóm chuyên môn:** TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân | **Kho độc lập:** `vbc-official/dgt-pdpd-dpia-dossier-a05` | **Giấy phép:** MIT

Hướng dẫn thu thập luồng dữ liệu, đánh giá rủi ro và hoàn thiện bộ Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA) theo Luật Bảo vệ dữ liệu cá nhân 2025 để nộp tới Cục An ninh mạng và phòng, chống tội phạm sử dụng công nghệ cao (A05 - Bộ Công an).

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA) nộp Cục A05** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp đóng vai trò Bên kiểm soát dữ liệu, Bên kiểm soát và xử lý dữ liệu, hoặc Bên xử lý dữ liệu cá nhân phải lập DPIA theo quy định.
- Cần nộp hồ sơ DPIA lần đầu trong thời hạn 60 ngày kể từ ngày bắt đầu xử lý dữ liệu cá nhân hoặc cập nhật khi có thay đổi lớn.
- Chuẩn bị tài liệu giải trình khi có đợt kiểm tra tuân thủ của Cục A05 Bộ Công an.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `dgt-pdpd-dpia-dossier-a05` để thực hiện: Lập Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA) nộp Cục A05."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA) nộp Cục A05."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA) nộp Cục A05."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Bảo vệ dữ liệu cá nhân 2025 - nghĩa vụ lập, lưu giữ và nộp Hồ sơ đánh giá tác động xử lý dữ liệu cá nhân (DPIA).
- Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Nghị định 356/2025/NĐ-CP (hướng dẫn thi hành và mẫu biểu nộp hồ sơ).
- Tiêu chuẩn kỹ thuật bảo mật dữ liệu và phân loại dữ liệu cá nhân cơ bản, dữ liệu cá nhân nhạy cảm.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin pháp nhân & DPO** | Tên doanh nghiệp, MST, địa chỉ, thông tin Tổ chức/Cá nhân phụ trách bảo vệ dữ liệu cá nhân (DPO). |
| **Bản đồ luồng dữ liệu (Data Mapping)** | Nguồn thu thập, loại dữ liệu (cơ bản/nhạy cảm), mục đích xử lý, nơi lưu trữ và các bên thứ ba được chia sẻ. |
| **Hồ sơ biện pháp bảo vệ** | Các biện pháp kỹ thuật (mã hóa, phân quyền, tường lửa, log) và biện pháp tổ chức (quy chế nội bộ, NDA). |
| **Đánh giá rủi ro & tác động** | Các kịch bản rủi ro lộ lọt dữ liệu, mức độ ảnh hưởng tới chủ thể dữ liệu và giải pháp giảm thiểu. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin pháp nhân & DPO": "<Tên doanh nghiệp, MST, địa chỉ, thông tin Tổ chứ>",
  "Bản đồ luồng dữ liệu (Data Mapping)": "<Nguồn thu thập, loại dữ liệu (cơ bản/nhạy cảm), >",
  "Hồ sơ biện pháp bảo vệ": "<Các biện pháp kỹ thuật (mã hóa, phân quyền, tườn>",
  "Đánh giá rủi ro & tác động": "<Các kịch bản rủi ro lộ lọt dữ liệu, mức độ ảnh h>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định vai trò pháp lý và phạm vi lập DPIA
  - Xác định doanh nghiệp là Bên kiểm soát (Controller), Bên xử lý (Processor) hay Bên kiểm soát và xử lý dữ liệu cho từng nghiệp vụ (HR, Khách hàng, Đối tác).
  - Kiểm tra danh mục dữ liệu cá nhân cơ bản và dữ liệu cá nhân nhạy cảm (tài chính, sức khỏe, vị trí, sinh trắc học...) đang xử lý.

### Bước 2: Lập bảng kiểm kê luồng dữ liệu (RoPA / Data Inventory)
  - Thống kê đầy đủ: Loại dữ liệu -> Căn cứ pháp lý xử lý -> Thời gian lưu trữ -> Bên thứ ba tiếp nhận (nhà vận chuyển, cổng thanh toán, CRM).
  - Vẽ sơ đồ luồng dữ liệu (Data Flow Diagram) từ điểm thu thập đến điểm lưu trữ và tiêu hủy.

### Bước 3: Đánh giá rủi ro và các biện pháp giảm thiểu
  - Chấm điểm rủi ro theo ma trận Xác suất x Mức độ nghiêm trọng đối với từng nhóm dữ liệu nhạy cảm.
  - Liệt kê các biện pháp bảo vệ hiện có (mã hóa AES/TLS, MFA, kiểm soát truy cập theo vai trò RBAC, sao lưu định kỳ).

### Bước 4: Soạn thảo Hồ sơ DPIA và bộ tài liệu đính kèm
  - Điền đầy đủ thông tin vào Mẫu Hồ sơ DPIA theo quy định hiện hành của Bộ Công an.
  - Đính kèm bản sao ĐKKD, Quyết định chỉ định DPO/bộ phận bảo vệ dữ liệu, Chính sách bảo mật và mẫu văn bản xin sự đồng ý.

### Bước 5: Nộp hồ sơ tới Cục A05 và thiết lập lịch rà soát
  - Nộp hồ sơ trực tuyến qua Cổng thông tin bảo vệ dữ liệu cá nhân hoặc gửi bản cứng có ký đóng dấu tới Cục A05 theo hướng dẫn.
  - Lưu trữ biên nhận nộp và thiết lập lịch cập nhật DPIA mỗi 6 tháng hoặc ngay khi thay đổi mục đích/bên xử lý dữ liệu.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thời hạn nộp lần đầu: Trong vòng 60 ngày kể từ ngày tiến hành xử lý dữ liệu cá nhân.
- Thời hạn cập nhật: Cập nhật và gửi bổ sung trong vòng 10 ngày khi có thay đổi lớn (đổi tên, đổi DPO, thêm mục đích/bên xử lý mới hoặc giải thể).
- Công thức đánh giá rủi ro: Mức rủi ro = Khả năng xảy ra sự cố (1-5) x Mức độ tác động tới chủ thể dữ liệu (1-5).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Kê khai thiếu nhóm dữ liệu nhân sự nội bộ (hồ sơ khám sức khỏe, tài khoản ngân hàng, vân tay chấm công) mà chỉ kê khai dữ liệu khách hàng.
- [!] Không phân biệt được dữ liệu cá nhân cơ bản và dữ liệu cá nhân nhạy cảm (như thông tin thẻ, dữ liệu sức khỏe, định vị).
- [!] Nộp DPIA nhưng không có tài liệu chứng minh sự đồng ý của chủ thể dữ liệu hoặc thiếu Quyết định bổ nhiệm DPO.

### Checklist đầu ra bắt buộc
- [ ] Bản đồ luồng dữ liệu (Data Mapping & RoPA) cho toàn bộ phòng ban trong doanh nghiệp.
- [ ] Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA) hoàn chỉnh theo mẫu nộp Cục A05.
- [ ] Quyết định chỉ định bộ phận/nhân sự phụ trách bảo vệ dữ liệu cá nhân (DPO) và Quy chế bảo mật nội bộ.
- [ ] Biên nhận nộp hồ sơ tới Cục A05 và lịch theo dõi cập nhật định kỳ.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/dgt-pdpd-dpia-dossier-a05.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\dgt-pdpd-dpia-dossier-a05` (Windows) hoặc `~/.gemini/config/plugins/dgt-pdpd-dpia-dossier-a05` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/dgt-pdpd-dpia-dossier-a05/` vào `.agents/skills/dgt-pdpd-dpia-dossier-a05` hoặc `.claude/skills/dgt-pdpd-dpia-dossier-a05`.

### Cấu trúc tệp trong Repository
```text
dgt-pdpd-dpia-dossier-a05/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/dgt-pdpd-dpia-dossier-a05/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
