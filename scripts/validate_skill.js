#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
