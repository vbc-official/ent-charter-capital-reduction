#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="008"
SKILL_SLUG="ent-charter-capital-reduction"
REPO_URL="https://github.com/vbc-official/ent-charter-capital-reduction.git"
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
  printf '  - %s: %s\n' "Lý do giảm vốn" "Giảm do hoàn trả vốn sau 2 năm hoạt động, do không góp đủ trong 90 ngày, hay do mua lại phần vốn góp/cổ phần."
  printf '  - %s: %s\n' "Báo cáo tài chính gần nhất" "Bảng cân đối kế toán và danh sách các khoản nợ, nghĩa vụ tài sản hiện có của công ty."
  printf '  - %s: %s\n' "Mức vốn trước và sau khi giảm" "Vốn điều lệ hiện tại, số vốn dự kiến giảm, mức vốn còn lại và tỷ lệ sở hữu sau khi giảm."
  printf '  - %s: %s\n' "Thông tin chủ nợ và cam kết" "Danh sách chủ nợ (nếu có) và phương án thanh toán đủ các khoản nợ và nghĩa vụ tài sản."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Nghị quyết/Quyết định và Biên bản họp về việc giảm vốn điều lệ."
  printf '%s\n' "2. [ ] Báo cáo tài chính gần nhất kèm bản cam kết bảo đảm thanh toán đủ nợ."
  printf '%s\n' "3. [ ] Thông báo thay đổi nội dung đăng ký doanh nghiệp và danh sách thành viên mới."
  printf '%s\n' "4. [ ] Checklist kiểm tra điều kiện 2 năm và đối chiếu vốn pháp định ngành nghề."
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
