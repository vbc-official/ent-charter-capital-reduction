#!/usr/bin/env python3
"""Python runner and input validator for ent-charter-capital-reduction."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "008",
  "slug": "ent-charter-capital-reduction",
  "title": "Thủ tục giảm vốn điều lệ hợp pháp và thông báo chủ nợ",
  "description": "Hướng dẫn quy trình giảm vốn điều lệ đúng điều kiện luật định (hoạt động liên tục trên 2 năm, do không góp đủ vốn trong 90 ngày hoặc mua lại phần vốn góp/cổ phần), kèm hồ sơ bảo đảm thanh toán nợ.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Lý do giảm vốn",
      "detail": "Giảm do hoàn trả vốn sau 2 năm hoạt động, do không góp đủ trong 90 ngày, hay do mua lại phần vốn góp/cổ phần."
    },
    {
      "field": "Báo cáo tài chính gần nhất",
      "detail": "Bảng cân đối kế toán và danh sách các khoản nợ, nghĩa vụ tài sản hiện có của công ty."
    },
    {
      "field": "Mức vốn trước và sau khi giảm",
      "detail": "Vốn điều lệ hiện tại, số vốn dự kiến giảm, mức vốn còn lại và tỷ lệ sở hữu sau khi giảm."
    },
    {
      "field": "Thông tin chủ nợ và cam kết",
      "detail": "Danh sách chủ nợ (nếu có) và phương án thanh toán đủ các khoản nợ và nghĩa vụ tài sản."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện pháp lý để được giảm vốn điều lệ",
      "actions": [
        "Nếu hoàn trả vốn cho thành viên/cổ đông: xác minh công ty đã hoạt động liên tục từ 02 năm trở lên kể từ ngày đăng ký thành lập.",
        "Kiểm tra báo cáo tài chính gần nhất để chứng minh bảo đảm thanh toán đủ các khoản nợ và nghĩa vụ tài sản khác sau khi đã hoàn trả."
      ]
    },
    {
      "stepTitle": "Thông qua Quyết định giảm vốn và rà soát nghĩa vụ nợ",
      "actions": [
        "Tổ chức họp HĐTV/ĐHĐCĐ hoặc Chủ sở hữu ban hành Quyết định giảm vốn điều lệ.",
        "Lập văn bản cam kết bảo đảm thanh toán đủ các khoản nợ và nghĩa vụ tài sản khác sau khi giảm vốn."
      ]
    },
    {
      "stepTitle": "Thực hiện chi trả hoàn vốn hoặc điều chỉnh sổ sách",
      "actions": [
        "Thực hiện chuyển khoản hoàn trả phần vốn góp tương ứng theo tỷ lệ sở hữu (nếu hoàn trả vốn).",
        "Nếu giảm vốn do chưa góp đủ trong 90 ngày: đối chiếu số vốn thực góp trên sổ sách kế toán và sao kê ngân hàng."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ đăng ký giảm vốn điều lệ",
      "actions": [
        "Chuẩn bị Thông báo thay đổi nội dung đăng ký doanh nghiệp, Quyết định, Biên bản họp, Báo cáo tài chính gần nhất (đối với trường hợp hoàn trả vốn).",
        "Nộp hồ sơ trực tuyến qua Cổng thông tin quốc gia và nhận Giấy chứng nhận ĐKDN mới."
      ]
    },
    {
      "stepTitle": "Cập nhật nội bộ và thông báo cho các bên liên quan",
      "actions": [
        "Cập nhật Sổ đăng ký thành viên/cổ đông và thu hồi/cấp đổi Giấy chứng nhận phần vốn góp.",
        "Thông báo cho ngân hàng, đối tác lớn hoặc cơ quan cấp phép chuyên ngành nếu mức vốn mới ảnh hưởng đến điều kiện ngành nghề."
      ]
    }
  ],
  "rules": [
    "Điều kiện 2 năm: Đối với trường hợp hoàn trả một phần vốn góp, công ty phải hoạt động kinh doanh liên tục từ 02 năm trở lên (tính từ ngày đăng ký thành lập, trừ thời gian tạm ngừng) và phải bảo đảm thanh toán đủ nợ sau khi hoàn trả.",
    "Thời hạn xử lý khi không góp đủ vốn: Phải đăng ký thay đổi vốn điều lệ trong 30 ngày kể từ ngày cuối cùng phải góp đủ vốn (tức ngày thứ 90).",
    "Kiểm soát vốn pháp định: Vốn điều lệ sau khi giảm tuyệt đối không được thấp hơn mức vốn pháp định nếu công ty đang kinh doanh ngành nghề yêu cầu vốn pháp định."
  ],
  "pitfalls": [
    "Xin giảm vốn theo hình thức hoàn trả khi công ty chưa đủ 02 năm hoạt động liên tục.",
    "Thiếu Báo cáo tài chính tại kỳ gần nhất với thời điểm quyết định giảm vốn hoặc trên BCTC thể hiện công ty mất khả năng thanh toán nợ ngắn hạn.",
    "Giảm vốn điều lệ xuống thấp hơn mức vốn pháp định của ngành nghề đang đăng ký (như bất động sản, bảo vệ, lữ hành)."
  ],
  "checklist": [
    "Nghị quyết/Quyết định và Biên bản họp về việc giảm vốn điều lệ.",
    "Báo cáo tài chính gần nhất kèm bản cam kết bảo đảm thanh toán đủ nợ.",
    "Thông báo thay đổi nội dung đăng ký doanh nghiệp và danh sách thành viên mới.",
    "Checklist kiểm tra điều kiện 2 năm và đối chiếu vốn pháp định ngành nghề."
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
