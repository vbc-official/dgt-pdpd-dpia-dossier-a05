#!/usr/bin/env python3
"""Python runner and input validator for dgt-pdpd-dpia-dossier-a05."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "083",
  "slug": "dgt-pdpd-dpia-dossier-a05",
  "title": "Lập Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA) nộp Cục A05",
  "description": "Hướng dẫn thu thập luồng dữ liệu, đánh giá rủi ro và hoàn thiện bộ Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA) theo Luật Bảo vệ dữ liệu cá nhân 2025 để nộp tới Cục An ninh mạng và phòng, chống tội phạm sử dụng công nghệ cao (A05 - Bộ Công an).",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin pháp nhân & DPO",
      "detail": "Tên doanh nghiệp, MST, địa chỉ, thông tin Tổ chức/Cá nhân phụ trách bảo vệ dữ liệu cá nhân (DPO)."
    },
    {
      "field": "Bản đồ luồng dữ liệu (Data Mapping)",
      "detail": "Nguồn thu thập, loại dữ liệu (cơ bản/nhạy cảm), mục đích xử lý, nơi lưu trữ và các bên thứ ba được chia sẻ."
    },
    {
      "field": "Hồ sơ biện pháp bảo vệ",
      "detail": "Các biện pháp kỹ thuật (mã hóa, phân quyền, tường lửa, log) và biện pháp tổ chức (quy chế nội bộ, NDA)."
    },
    {
      "field": "Đánh giá rủi ro & tác động",
      "detail": "Các kịch bản rủi ro lộ lọt dữ liệu, mức độ ảnh hưởng tới chủ thể dữ liệu và giải pháp giảm thiểu."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định vai trò pháp lý và phạm vi lập DPIA",
      "actions": [
        "Xác định doanh nghiệp là Bên kiểm soát (Controller), Bên xử lý (Processor) hay Bên kiểm soát và xử lý dữ liệu cho từng nghiệp vụ (HR, Khách hàng, Đối tác).",
        "Kiểm tra danh mục dữ liệu cá nhân cơ bản và dữ liệu cá nhân nhạy cảm (tài chính, sức khỏe, vị trí, sinh trắc học...) đang xử lý."
      ]
    },
    {
      "stepTitle": "Lập bảng kiểm kê luồng dữ liệu (RoPA / Data Inventory)",
      "actions": [
        "Thống kê đầy đủ: Loại dữ liệu -> Căn cứ pháp lý xử lý -> Thời gian lưu trữ -> Bên thứ ba tiếp nhận (nhà vận chuyển, cổng thanh toán, CRM).",
        "Vẽ sơ đồ luồng dữ liệu (Data Flow Diagram) từ điểm thu thập đến điểm lưu trữ và tiêu hủy."
      ]
    },
    {
      "stepTitle": "Đánh giá rủi ro và các biện pháp giảm thiểu",
      "actions": [
        "Chấm điểm rủi ro theo ma trận Xác suất x Mức độ nghiêm trọng đối với từng nhóm dữ liệu nhạy cảm.",
        "Liệt kê các biện pháp bảo vệ hiện có (mã hóa AES/TLS, MFA, kiểm soát truy cập theo vai trò RBAC, sao lưu định kỳ)."
      ]
    },
    {
      "stepTitle": "Soạn thảo Hồ sơ DPIA và bộ tài liệu đính kèm",
      "actions": [
        "Điền đầy đủ thông tin vào Mẫu Hồ sơ DPIA theo quy định hiện hành của Bộ Công an.",
        "Đính kèm bản sao ĐKKD, Quyết định chỉ định DPO/bộ phận bảo vệ dữ liệu, Chính sách bảo mật và mẫu văn bản xin sự đồng ý."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ tới Cục A05 và thiết lập lịch rà soát",
      "actions": [
        "Nộp hồ sơ trực tuyến qua Cổng thông tin bảo vệ dữ liệu cá nhân hoặc gửi bản cứng có ký đóng dấu tới Cục A05 theo hướng dẫn.",
        "Lưu trữ biên nhận nộp và thiết lập lịch cập nhật DPIA mỗi 6 tháng hoặc ngay khi thay đổi mục đích/bên xử lý dữ liệu."
      ]
    }
  ],
  "rules": [
    "Thời hạn nộp lần đầu: Trong vòng 60 ngày kể từ ngày tiến hành xử lý dữ liệu cá nhân.",
    "Thời hạn cập nhật: Cập nhật và gửi bổ sung trong vòng 10 ngày khi có thay đổi lớn (đổi tên, đổi DPO, thêm mục đích/bên xử lý mới hoặc giải thể).",
    "Công thức đánh giá rủi ro: Mức rủi ro = Khả năng xảy ra sự cố (1-5) x Mức độ tác động tới chủ thể dữ liệu (1-5)."
  ],
  "pitfalls": [
    "Kê khai thiếu nhóm dữ liệu nhân sự nội bộ (hồ sơ khám sức khỏe, tài khoản ngân hàng, vân tay chấm công) mà chỉ kê khai dữ liệu khách hàng.",
    "Không phân biệt được dữ liệu cá nhân cơ bản và dữ liệu cá nhân nhạy cảm (như thông tin thẻ, dữ liệu sức khỏe, định vị).",
    "Nộp DPIA nhưng không có tài liệu chứng minh sự đồng ý của chủ thể dữ liệu hoặc thiếu Quyết định bổ nhiệm DPO."
  ],
  "checklist": [
    "Bản đồ luồng dữ liệu (Data Mapping & RoPA) cho toàn bộ phòng ban trong doanh nghiệp.",
    "Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA) hoàn chỉnh theo mẫu nộp Cục A05.",
    "Quyết định chỉ định bộ phận/nhân sự phụ trách bảo vệ dữ liệu cá nhân (DPO) và Quy chế bảo mật nội bộ.",
    "Biên nhận nộp hồ sơ tới Cục A05 và lịch theo dõi cập nhật định kỳ."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
