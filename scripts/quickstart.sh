#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="083"
SKILL_SLUG="dgt-pdpd-dpia-dossier-a05"
REPO_URL="https://github.com/vbc-official/dgt-pdpd-dpia-dossier-a05.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin pháp nhân & DPO" "Tên doanh nghiệp, MST, địa chỉ, thông tin Tổ chức/Cá nhân phụ trách bảo vệ dữ liệu cá nhân (DPO)."
  printf '  - %s: %s\n' "Bản đồ luồng dữ liệu (Data Mapping)" "Nguồn thu thập, loại dữ liệu (cơ bản/nhạy cảm), mục đích xử lý, nơi lưu trữ và các bên thứ ba được chia sẻ."
  printf '  - %s: %s\n' "Hồ sơ biện pháp bảo vệ" "Các biện pháp kỹ thuật (mã hóa, phân quyền, tường lửa, log) và biện pháp tổ chức (quy chế nội bộ, NDA)."
  printf '  - %s: %s\n' "Đánh giá rủi ro & tác động" "Các kịch bản rủi ro lộ lọt dữ liệu, mức độ ảnh hưởng tới chủ thể dữ liệu và giải pháp giảm thiểu."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản đồ luồng dữ liệu (Data Mapping & RoPA) cho toàn bộ phòng ban trong doanh nghiệp."
  printf '%s\n' "2. [ ] Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA) hoàn chỉnh theo mẫu nộp Cục A05."
  printf '%s\n' "3. [ ] Quyết định chỉ định bộ phận/nhân sự phụ trách bảo vệ dữ liệu cá nhân (DPO) và Quy chế bảo mật nội bộ."
  printf '%s\n' "4. [ ] Biên nhận nộp hồ sơ tới Cục A05 và lịch theo dõi cập nhật định kỳ."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
