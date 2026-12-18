#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
